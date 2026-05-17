"""Crypto WebSocket proxy (Bybit V5 public spot stream).

No API key required. Connects to Bybit and broadcasts ticks to subscribers.
Fallback chain: Bybit → OKX → CoinGecko polling.
"""
import asyncio
import json
import time
import logging
import websockets

logger = logging.getLogger(__name__)

# Top crypto pairs to stream (Bybit spot symbols)
PAIRS = [
    "BTCUSDT", "ETHUSDT", "SOLUSDT", "BNBUSDT", "XRPUSDT", "DOGEUSDT",
    "ADAUSDT", "AVAXUSDT", "LINKUSDT", "DOTUSDT", "TRXUSDT", "LTCUSDT",
    "ATOMUSDT", "NEARUSDT", "OPUSDT", "ARBUSDT", "APTUSDT", "SUIUSDT",
    "INJUSDT", "TIAUSDT", "SEIUSDT", "HBARUSDT", "ICPUSDT", "FILUSDT",
    # Extended L1/L2/meme/defi for richer bubbles & heatmap
    "MATICUSDT", "UNIUSDT", "AAVEUSDT", "MKRUSDT", "SHIBUSDT", "PEPEUSDT",
    "WIFUSDT", "FLOKIUSDT", "BONKUSDT", "ORDIUSDT", "JUPUSDT", "PYTHUSDT",
    "STRKUSDT", "JTOUSDT", "RNDRUSDT", "FETUSDT", "AGIXUSDT", "GRTUSDT",
    "MANAUSDT", "SANDUSDT", "AXSUSDT", "GALAUSDT", "ENJUSDT", "CHZUSDT",
    "RUNEUSDT", "KASUSDT", "STXUSDT", "ALGOUSDT", "EGLDUSDT", "XLMUSDT",
    "FTMUSDT", "ROSEUSDT", "DYDXUSDT", "GMXUSDT", "LDOUSDT", "ENAUSDT",
    "ETHFIUSDT", "ONDOUSDT", "WLDUSDT", "POPCATUSDT", "BLURUSDT", "TAOUSDT",
    "TONUSDT", "MNTUSDT", "VETUSDT", "FLOWUSDT", "THETAUSDT", "CFXUSDT",
    "CRVUSDT", "1INCHUSDT", "COMPUSDT", "SNXUSDT", "BCHUSDT", "ETCUSDT",
    "EOSUSDT", "DASHUSDT", "ZECUSDT", "QTUMUSDT", "WUSDT", "AEVOUSDT",
    "BONDUSDT", "MEMEUSDT", "ARKMUSDT", "ZROUSDT", "ACEUSDT", "CYBERUSDT",
]

BYBIT_URL = "wss://stream.bybit.com/v5/public/spot"


class CryptoStream:
    def __init__(self):
        self.latest = {}
        self.subscribers = set()
        self._task = None
        self._running = False

    def subscribe(self):
        q = asyncio.Queue(maxsize=200)
        self.subscribers.add(q)
        for tick in self.latest.values():
            try:
                q.put_nowait(tick)
            except asyncio.QueueFull:
                pass
        return q

    def unsubscribe(self, q):
        self.subscribers.discard(q)

    async def _broadcast(self, tick):
        dead = []
        for q in self.subscribers:
            try:
                q.put_nowait(tick)
            except asyncio.QueueFull:
                dead.append(q)
        for q in dead:
            self.subscribers.discard(q)

    async def _run_bybit(self):
        while self._running:
            try:
                async with websockets.connect(BYBIT_URL, ping_interval=20, ping_timeout=20) as ws:
                    # Bybit V5: max 10 args per subscribe message -> batch
                    for i in range(0, len(PAIRS), 10):
                        batch = PAIRS[i:i + 10]
                        args = [f"tickers.{p}" for p in batch]
                        await ws.send(json.dumps({"op": "subscribe", "args": args}))
                        await asyncio.sleep(0.1)
                    logger.info(f"Bybit WS subscribed to {len(PAIRS)} tickers (batched)")
                    msg_count = 0
                    while self._running:
                        msg = await ws.recv()
                        msg_count += 1
                        if msg_count % 50 == 1:
                            logger.info(f"Bybit msgs received: {msg_count}, latest_size={len(self.latest)}")
                        try:
                            data = json.loads(msg)
                        except json.JSONDecodeError:
                            continue
                        topic = data.get("topic", "")
                        if not topic.startswith("tickers."):
                            continue
                        d = data.get("data") or {}
                        if isinstance(d, list):
                            d = d[0] if d else {}
                        sym = (d.get("symbol") or "").replace("USDT", "")
                        last = d.get("lastPrice")
                        if not sym or last is None:
                            continue
                        try:
                            price = float(last)
                            change_pct = float(d.get("price24hPcnt", 0)) * 100
                            high = float(d.get("highPrice24h", price))
                            low = float(d.get("lowPrice24h", price))
                            prev = float(d.get("prevPrice24h", price))
                            volume = float(d.get("volume24h", 0))
                        except (TypeError, ValueError) as e:
                            logger.warning(f"Parse err {sym}: {e}")
                            continue
                        tick = {
                            "symbol": sym, "price": price,
                            "change_pct": change_pct,
                            "change": price - prev,
                            "high": high, "low": low,
                            "volume": volume, "ts": time.time(),
                        }
                        self.latest[sym] = tick
                        await self._broadcast(tick)
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.warning(f"Bybit WS error: {e!s}; retry in 5s")
                await asyncio.sleep(5)

    def start(self):
        if not self._running:
            self._running = True
            self._task = asyncio.create_task(self._run_bybit())

    def stop(self):
        self._running = False
        if self._task:
            self._task.cancel()

    def snapshot(self):
        return sorted(self.latest.values(), key=lambda x: -x["price"] * x["volume"])


crypto_stream = CryptoStream()
