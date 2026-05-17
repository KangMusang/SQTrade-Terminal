"""Live market data via Yahoo Finance public chart endpoints.

Uses concurrent HTTP requests with browser UA; caches results per-symbol.
NO API key required.
"""
import requests
import time
import threading
from concurrent.futures import ThreadPoolExecutor

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"

# Symbol mapping for display ↔ Yahoo
INDICES_YH = [
    ("SPX", "^GSPC", "S&P 500", "Americas"),
    ("NDX", "^NDX", "Nasdaq 100", "Americas"),
    ("DJI", "^DJI", "Dow Jones", "Americas"),
    ("RUT", "^RUT", "Russell 2000", "Americas"),
    ("BVSP", "^BVSP", "Bovespa", "Americas"),
    ("FTSE", "^FTSE", "FTSE 100", "EMEA"),
    ("DAX", "^GDAXI", "DAX", "EMEA"),
    ("CAC", "^FCHI", "CAC 40", "EMEA"),
    ("IBEX", "^IBEX", "IBEX 35", "EMEA"),
    ("N225", "^N225", "Nikkei 225", "Asia/Pacific"),
    ("HSI", "^HSI", "Hang Seng", "Asia/Pacific"),
    ("SSEC", "000001.SS", "Shanghai Composite", "Asia/Pacific"),
    ("KOSPI", "^KS11", "KOSPI", "Asia/Pacific"),
    ("ASX", "^AXJO", "ASX 200", "Asia/Pacific"),
    ("JKSE", "^JKSE", "Jakarta Composite", "Asia/Pacific"),
]

FX_YH = [
    ("EUR/USD", "EURUSD=X"), ("USD/JPY", "USDJPY=X"), ("GBP/USD", "GBPUSD=X"),
    ("USD/CHF", "USDCHF=X"), ("AUD/USD", "AUDUSD=X"), ("USD/CAD", "USDCAD=X"),
    ("USD/CNY", "USDCNY=X"), ("EUR/GBP", "EURGBP=X"), ("USD/IDR", "USDIDR=X"),
]

COMMODITIES_YH = [
    ("Crude Oil WTI", "CL", "CL=F"),
    ("Brent Crude", "BZ", "BZ=F"),
    ("Natural Gas", "NG", "NG=F"),
    ("Gold", "GC", "GC=F"),
    ("Silver", "SI", "SI=F"),
    ("Copper", "HG", "HG=F"),
    ("Platinum", "PL", "PL=F"),
    ("Wheat", "ZW", "ZW=F"),
    ("Corn", "ZC", "ZC=F"),
    ("Coffee", "KC", "KC=F"),
]

# Map company symbol → Yahoo ticker
STOCK_YH = {
    "AAPL": "AAPL", "MSFT": "MSFT", "GOOGL": "GOOGL", "AMZN": "AMZN", "NVDA": "NVDA",
    "META": "META", "TSLA": "TSLA", "BRK.B": "BRK-B", "JPM": "JPM", "V": "V",
    "XOM": "XOM", "WMT": "WMT", "JNJ": "JNJ", "PG": "PG", "MA": "MA",
    "UNH": "UNH", "ORCL": "ORCL", "HD": "HD", "CVX": "CVX", "TSM": "TSM",
    # Indonesian
    "BBCA": "BBCA.JK", "BBRI": "BBRI.JK", "BMRI": "BMRI.JK", "TLKM": "TLKM.JK",
    "ASII": "ASII.JK", "GOTO": "GOTO.JK", "UNVR": "UNVR.JK", "ICBP": "ICBP.JK",
    "ANTM": "ANTM.JK", "ADRO": "ADRO.JK",
    # Extra global
    "BABA": "BABA", "TCEHY": "TCEHY", "ASML": "ASML", "TM": "TM",
    "SAP": "SAP", "NESN": "NESN.SW", "LVMH": "MC.PA", "SHEL": "SHEL", "BP": "BP",
    "TTE": "TTE",
}

_cache_lock = threading.RLock()
_quote_cache = {}  # symbol(yahoo) -> {ts, data}
TTL = 15  # seconds

def _fetch_one(yh_sym):
    """Fetch single quote from Yahoo chart endpoint."""
    try:
        r = requests.get(
            f"https://query1.finance.yahoo.com/v8/finance/chart/{yh_sym}",
            params={"interval": "1m", "range": "1d"},
            headers={"User-Agent": UA, "Accept": "application/json"},
            timeout=6,
        )
        if r.status_code != 200:
            return None
        j = r.json()
        result = (j.get("chart", {}).get("result") or [None])[0]
        if not result:
            return None
        meta = result.get("meta", {})
        price = meta.get("regularMarketPrice")
        prev = meta.get("chartPreviousClose") or meta.get("previousClose")
        if price is None or prev is None:
            return None
        change = price - prev
        change_pct = (change / prev * 100) if prev else 0
        return {
            "price": float(price),
            "change": float(change),
            "change_pct": float(change_pct),
            "previous_close": float(prev),
            "volume": meta.get("regularMarketVolume") or 0,
            "currency": meta.get("currency", "USD"),
            "exchange": meta.get("exchangeName", ""),
            "ts": time.time(),
        }
    except Exception:
        return None


def get_quotes(yh_symbols):
    """Get cached/fresh quotes for a list of yahoo tickers. Returns dict {yh_sym: data or None}."""
    now = time.time()
    fresh, stale = {}, []
    with _cache_lock:
        for s in yh_symbols:
            c = _quote_cache.get(s)
            if c and (now - c["ts"]) < TTL:
                fresh[s] = c
            else:
                stale.append(s)
    # Fetch stale in parallel
    if stale:
        with ThreadPoolExecutor(max_workers=min(10, len(stale))) as ex:
            results = list(ex.map(_fetch_one, stale))
        with _cache_lock:
            for sym, data in zip(stale, results):
                if data:
                    _quote_cache[sym] = data
                    fresh[sym] = data
                elif sym in _quote_cache:
                    # keep stale cache
                    fresh[sym] = _quote_cache[sym]
    return fresh


def live_indices():
    yh_syms = [yh for _, yh, _, _ in INDICES_YH]
    q = get_quotes(yh_syms)
    out = []
    for sym, yh, name, region in INDICES_YH:
        d = q.get(yh)
        if d:
            out.append({
                "symbol": sym, "name": name, "region": region,
                "price": round(d["price"], 2), "change": round(d["change"], 2),
                "change_pct": round(d["change_pct"], 2),
            })
    return out


def live_fx():
    yh_syms = [yh for _, yh in FX_YH]
    q = get_quotes(yh_syms)
    out = []
    for pair, yh in FX_YH:
        d = q.get(yh)
        if d:
            digits = 4 if "JPY" not in pair and "IDR" not in pair else 2
            out.append({
                "pair": pair,
                "price": round(d["price"], digits),
                "change": round(d["change"], digits),
                "change_pct": round(d["change_pct"], 3),
            })
    return out


def live_commodities():
    yh_syms = [yh for _, _, yh in COMMODITIES_YH]
    q = get_quotes(yh_syms)
    out = []
    for name, sym, yh in COMMODITIES_YH:
        d = q.get(yh)
        if d:
            out.append({
                "name": name, "symbol": sym,
                "price": round(d["price"], 2),
                "change": round(d["change"], 2),
                "change_pct": round(d["change_pct"], 2),
            })
    return out


def live_stock_quote(internal_sym):
    """Get live quote for a specific stock symbol (internal)."""
    yh = STOCK_YH.get(internal_sym.upper())
    if not yh:
        return None
    q = get_quotes([yh])
    return q.get(yh)


def _yh_chart_history(yh_sym, interval="1d", range_="6mo"):
    """Fetch OHLC history from Yahoo. Returns list of {time, open, high, low, close, volume}."""
    try:
        r = requests.get(
            f"https://query1.finance.yahoo.com/v8/finance/chart/{yh_sym}",
            params={"interval": interval, "range": range_},
            headers={"User-Agent": UA, "Accept": "application/json"},
            timeout=8,
        )
        if r.status_code != 200:
            return []
        j = r.json()
        result = (j.get("chart", {}).get("result") or [None])[0]
        if not result:
            return []
        timestamps = result.get("timestamp") or []
        ind = (result.get("indicators", {}).get("quote") or [{}])[0]
        opens = ind.get("open") or []
        highs = ind.get("high") or []
        lows = ind.get("low") or []
        closes = ind.get("close") or []
        volumes = ind.get("volume") or []
        out = []
        for i, ts in enumerate(timestamps):
            o, h, l, c = opens[i] if i < len(opens) else None, highs[i] if i < len(highs) else None, lows[i] if i < len(lows) else None, closes[i] if i < len(closes) else None
            if c is None or o is None:
                continue
            out.append({
                "time": int(ts),
                "open": round(float(o), 4),
                "high": round(float(h or o), 4),
                "low": round(float(l or o), 4),
                "close": round(float(c), 4),
                "volume": int(volumes[i] or 0) if i < len(volumes) else 0,
            })
        return out
    except Exception:
        return []


_HISTORY_CACHE = {}  # (yh_sym, interval, range_) -> (ts, data)
_HISTORY_TTL = 60  # 60s cache for OHLC


def get_history(yh_sym, interval="1d", range_="6mo"):
    key = (yh_sym, interval, range_)
    now = time.time()
    with _cache_lock:
        c = _HISTORY_CACHE.get(key)
        if c and (now - c[0]) < _HISTORY_TTL:
            return c[1]
    data = _yh_chart_history(yh_sym, interval, range_)
    if data:
        with _cache_lock:
            _HISTORY_CACHE[key] = (now, data)
    return data


def live_stock_quotes_bulk(internal_syms):
    yh_map = {s.upper(): STOCK_YH.get(s.upper()) for s in internal_syms}
    yh_list = [v for v in yh_map.values() if v]
    if not yh_list:
        return {}
    q = get_quotes(yh_list)
    out = {}
    for sym, yh in yh_map.items():
        if yh and yh in q:
            out[sym] = q[yh]
    return out
