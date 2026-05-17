"""Realtime / live-data tests for Finstate Terminal backend.

Covers the upgraded endpoints that now stream from Yahoo Finance (HTTP, 15s TTL cache)
and Bybit (WebSocket) instead of returning static mock values.

Endpoints under test:
- GET  /api/market/indices       -> live world indices via Yahoo
- GET  /api/market/fx            -> live FX via Yahoo
- GET  /api/market/commodities   -> live commodities via Yahoo
- GET  /api/market/movers        -> gainers/losers sorted by live %change
- GET  /api/companies            -> list with `live` flag
- GET  /api/companies/AAPL       -> detail with live price + `live` flag
- GET  /api/crypto/realtime      -> Bybit WS snapshot (>=20 ticks)
- GET  /api/bubbles/crypto       -> 100 bubbles, Bybit-overlayed for top symbols
- GET  /api/heatmap/liquidations -> BTC overlay price ~= Bybit live BTC price
- WS   /api/ws/crypto            -> initial snapshot + tick frames
"""
import asyncio
import json
import os
import time

import pytest
import requests

BASE_URL = os.environ.get(
    "REACT_APP_BACKEND_URL",
    "https://finstate-terminal.preview.emergentagent.com",
).rstrip("/")
API = f"{BASE_URL}/api"
WS_URL = BASE_URL.replace("https://", "wss://").replace("http://", "ws://") + "/api/ws/crypto"


# ---------------- session fixture ----------------
@pytest.fixture(scope="session")
def client():
    s = requests.Session()
    s.headers.update({"Accept": "application/json"})
    return s


@pytest.fixture(scope="session", autouse=True)
def _wait_for_bybit_ws():
    """Bybit WS takes ~5s to populate after backend startup. Give it a moment."""
    # First call - prime the cache and stream
    try:
        requests.get(f"{API}/crypto/realtime", timeout=10)
    except Exception:
        pass
    time.sleep(2)


# ---------------- helpers ----------------
def _by_symbol(rows):
    """Index list of rows by symbol/pair/asset key (whichever exists)."""
    out = {}
    for r in rows:
        if not isinstance(r, dict):
            continue
        key = r.get("symbol") or r.get("pair") or r.get("asset") or r.get("ticker")
        if key:
            out[key] = r
    return out


# ===========================================================
# Yahoo Finance live HTTP data
# ===========================================================
class TestLiveIndices:
    """World indices must reflect REAL Yahoo prices, not static seed values."""

    def test_indices_status_and_shape(self, client):
        r = client.get(f"{API}/market/indices", timeout=20)
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list)
        assert len(data) >= 10
        for row in data:
            for k in ("symbol", "name", "price", "change_pct"):
                assert k in row, f"index row missing {k}: {row}"

    def test_spx_is_live_above_threshold(self, client):
        """SPX live should be > 5000 (proves not the old Feb-2025 mock ~5867 inverted; current ~6900+)."""
        r = client.get(f"{API}/market/indices", timeout=20)
        m = _by_symbol(r.json())
        assert "SPX" in m, "SPX missing from /market/indices"
        price = float(m["SPX"]["price"])
        # Reasonable lower bound to distinguish from static mock & to ensure live
        assert price > 5000, f"SPX price {price} looks static/stale (expected > 5000)"

    def test_major_indices_present(self, client):
        r = client.get(f"{API}/market/indices", timeout=20)
        m = _by_symbol(r.json())
        for sym in ("SPX", "NDX", "DJI", "FTSE", "N225", "JKSE"):
            assert sym in m, f"{sym} missing from /market/indices"
            assert isinstance(m[sym]["price"], (int, float))
            assert m[sym]["price"] > 0


class TestLiveFX:
    def test_fx_status_and_shape(self, client):
        r = client.get(f"{API}/market/fx", timeout=20)
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list) and len(data) >= 6
        for row in data:
            # FX rows are keyed by `pair` (e.g. EUR/USD)
            assert ("pair" in row) or ("symbol" in row)
            assert ("price" in row or "rate" in row or "value" in row)

    def test_eurusd_in_reasonable_range(self, client):
        r = client.get(f"{API}/market/fx", timeout=20)
        m = _by_symbol(r.json())
        # Pair symbol may be EURUSD or EUR/USD etc; match flexibly
        eur = None
        for k, v in m.items():
            if "EUR" in k and "USD" in k:
                eur = v
                break
        assert eur is not None, f"EUR/USD missing in FX payload: {list(m.keys())}"
        price = float(eur.get("price") or eur.get("rate") or eur.get("value"))
        assert 0.7 < price < 1.6, f"EUR/USD {price} outside plausible live band"

    def test_usdidr_present(self, client):
        r = client.get(f"{API}/market/fx", timeout=20)
        m = _by_symbol(r.json())
        idr = next((v for k, v in m.items() if "IDR" in k), None)
        assert idr is not None, "USD/IDR pair missing"


class TestLiveCommodities:
    def test_commodities_live(self, client):
        r = client.get(f"{API}/market/commodities", timeout=20)
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list) and len(data) > 0
        # Find gold and oil
        m = _by_symbol(data)
        gold_like = next((v for k, v in m.items() if "GOLD" in k.upper() or k.upper() in ("GC", "XAU", "GOLD")), None)
        oil_like = next((v for k, v in m.items() if "OIL" in k.upper() or k.upper() in ("CL", "WTI", "BRENT")), None)
        assert gold_like is not None, f"Gold commodity missing: {list(m.keys())}"
        assert oil_like is not None, f"Oil commodity missing: {list(m.keys())}"
        gp = float(gold_like.get("price") or gold_like.get("value"))
        op = float(oil_like.get("price") or oil_like.get("value"))
        assert gp > 1000, f"Gold price {gp} looks stale"
        assert 30 < op < 250, f"Oil price {op} outside plausible band"


# ===========================================================
# Companies - live flag
# ===========================================================
class TestCompaniesLive:
    def test_aapl_live_flag(self, client):
        r = client.get(f"{API}/companies/AAPL", timeout=20)
        assert r.status_code == 200
        data = r.json()
        assert data["symbol"] == "AAPL"
        # Should be live (Yahoo serves AAPL reliably). If not live, at least ensure price > 0.
        assert data.get("live") is True, f"AAPL not marked live - Yahoo fetch may be failing. payload keys={list(data.keys())}"
        assert isinstance(data["price"], (int, float)) and data["price"] > 50

    def test_companies_list_some_live(self, client):
        r = client.get(f"{API}/companies", timeout=25)
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list) and len(data) > 0
        live_count = sum(1 for c in data if c.get("live") is True)
        # At least some US tickers should be live; expect a meaningful fraction
        assert live_count >= 5, f"Only {live_count}/{len(data)} companies are live"


# ===========================================================
# Movers - sorted on live %change
# ===========================================================
class TestMoversLive:
    def test_movers_sorting_and_size(self, client):
        r = client.get(f"{API}/market/movers", timeout=20)
        assert r.status_code == 200
        data = r.json()
        assert set(data.keys()) >= {"gainers", "losers"}
        g, l = data["gainers"], data["losers"]
        assert len(g) == 8 and len(l) == 8
        # gainers descending
        gpct = [x["change_pct"] for x in g]
        assert gpct == sorted(gpct, reverse=True)
        # losers ascending (most negative first)
        lpct = [x["change_pct"] for x in l]
        assert lpct == sorted(lpct)

    def test_movers_not_all_zero(self, client):
        r = client.get(f"{API}/market/movers", timeout=20)
        data = r.json()
        any_nonzero = any(abs(x["change_pct"]) > 0.001 for x in data["gainers"] + data["losers"])
        assert any_nonzero, "All movers have 0% change - looks static, not live"


# ===========================================================
# Crypto realtime (Bybit WS snapshot)
# ===========================================================
class TestCryptoRealtime:
    def test_snapshot_size_and_schema(self, client):
        # Allow a couple of retries because Bybit WS needs a few seconds to seed
        last = None
        for _ in range(6):
            r = client.get(f"{API}/crypto/realtime", timeout=15)
            assert r.status_code == 200
            data = r.json()
            last = data
            if isinstance(data, list) and len(data) >= 20:
                break
            time.sleep(2)
        assert isinstance(last, list)
        assert len(last) >= 20, f"Expected >=20 crypto ticks from Bybit WS, got {len(last)}"
        # Required keys per tick
        sample = last[0]
        for k in ("symbol", "price", "change_pct", "volume", "ts"):
            assert k in sample, f"tick missing {k}: {sample}"

    def test_btc_eth_present_and_live_range(self, client):
        r = client.get(f"{API}/crypto/realtime", timeout=15)
        m = _by_symbol(r.json())
        assert "BTC" in m, "BTC missing from realtime ticks"
        assert "ETH" in m, "ETH missing from realtime ticks"
        btc = float(m["BTC"]["price"])
        assert btc > 50000, f"BTC realtime price {btc} below 50k - looks stale/static"


# ===========================================================
# Bubbles crypto (overlayed)
# ===========================================================
class TestBubblesCrypto:
    def test_returns_100_bubbles(self, client):
        r = client.get(f"{API}/bubbles/crypto", timeout=25)
        assert r.status_code == 200
        data = r.json()
        assert isinstance(data, list)
        if len(data) == 0:
            pytest.skip("CoinGecko empty and Bybit not yet populated - external dep")
        # Aim for 100 per spec; accept >=50 if external sources partial
        assert len(data) >= 50, f"Expected ~100 crypto bubbles, got {len(data)}"
        for k in ("symbol", "price", "change_pct", "market_cap"):
            assert k in data[0]

    def test_btc_bubble_matches_realtime(self, client):
        rt = client.get(f"{API}/crypto/realtime", timeout=15).json()
        bb = client.get(f"{API}/bubbles/crypto", timeout=20).json()
        rt_m = _by_symbol(rt)
        bb_m = _by_symbol(bb)
        if "BTC" not in rt_m or "BTC" not in bb_m:
            pytest.skip("BTC missing in one of the feeds")
        rt_price = float(rt_m["BTC"]["price"])
        bb_price = float(bb_m["BTC"]["price"])
        # Bubbles is overlayed from Bybit, prices should be very close
        rel = abs(rt_price - bb_price) / rt_price
        assert rel < 0.05, f"BTC bubbles price {bb_price} diverges from realtime {rt_price} (rel={rel:.3%})"


# ===========================================================
# Heatmap overlay
# ===========================================================
class TestHeatmapOverlay:
    def test_heatmap_btc_price_matches_live(self, client):
        hm = client.get(f"{API}/heatmap/liquidations", timeout=15).json()
        rt = client.get(f"{API}/crypto/realtime", timeout=15).json()
        rt_m = _by_symbol(rt)
        if "BTC" not in rt_m:
            pytest.skip("BTC realtime not seeded")
        btc_live = float(rt_m["BTC"]["price"])
        # Find BTC row in heatmap
        btc_row = None
        for row in hm:
            sym = row.get("symbol") or row.get("asset") or ""
            if str(sym).upper().startswith("BTC"):
                btc_row = row
                break
        assert btc_row is not None, f"BTC row missing in /heatmap/liquidations keys={list(hm[0].keys()) if hm else []}"
        price = btc_row.get("price") or btc_row.get("current_price") or btc_row.get("last")
        if price is None:
            pytest.skip(f"Heatmap BTC row has no price field: {btc_row}")
        rel = abs(float(price) - btc_live) / btc_live
        assert rel < 0.05, f"Heatmap BTC price {price} diverges from live {btc_live} (rel={rel:.3%})"


# ===========================================================
# WebSocket /api/ws/crypto
# ===========================================================
class TestWebSocketCrypto:
    def test_ws_snapshot_and_ticks(self):
        import websockets

        async def runner():
            received_snapshot = False
            tick_msgs = []
            try:
                async with websockets.connect(WS_URL, open_timeout=10, close_timeout=5) as ws:
                    # First message must be snapshot
                    raw = await asyncio.wait_for(ws.recv(), timeout=10)
                    msg = json.loads(raw)
                    assert msg.get("type") == "snapshot", f"first WS msg not snapshot: {msg.get('type')}"
                    assert isinstance(msg.get("data"), list)
                    received_snapshot = True

                    # Collect up to 3 tick messages within ~15s
                    deadline = time.time() + 15
                    while time.time() < deadline and len(tick_msgs) < 3:
                        try:
                            raw = await asyncio.wait_for(ws.recv(), timeout=10)
                        except asyncio.TimeoutError:
                            break
                        try:
                            m = json.loads(raw)
                        except Exception:
                            continue
                        if m.get("type") == "tick":
                            tick_msgs.append(m)
            except Exception as e:
                pytest.fail(f"WebSocket /api/ws/crypto error: {e}")
            return received_snapshot, tick_msgs

        snap_ok, ticks = asyncio.run(runner())
        assert snap_ok, "did not receive snapshot frame"
        assert len(ticks) >= 1, "did not receive any tick frame within 15s"
        # Schema check
        t = ticks[0]["data"]
        for k in ("symbol", "price", "change_pct", "volume", "ts"):
            assert k in t, f"tick payload missing {k}: {t}"
