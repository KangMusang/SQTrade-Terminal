"""Backend tests for NEW endpoints: /api/chart/history and /api/macro/* + light regression."""
import os
import pytest
import requests

BASE_URL = os.environ.get('REACT_APP_BACKEND_URL', '').rstrip('/')
if not BASE_URL:
    # fall back to frontend/.env
    try:
        with open('/app/frontend/.env') as f:
            for line in f:
                if line.startswith('REACT_APP_BACKEND_URL='):
                    BASE_URL = line.split('=', 1)[1].strip().rstrip('/')
                    break
    except Exception:
        pass


@pytest.fixture(scope="module")
def s():
    sess = requests.Session()
    sess.headers.update({"Accept": "application/json"})
    return sess


# ---------- Chart history ----------
class TestChartHistory:
    def test_aapl_daily(self, s):
        r = s.get(f"{BASE_URL}/api/chart/history", params={"symbol": "AAPL", "interval": "1D"}, timeout=20)
        assert r.status_code == 200
        d = r.json()
        assert d["source"] == "yahoo"
        assert len(d["candles"]) >= 200, f"expected >=200 candles, got {len(d['candles'])}"
        c0 = d["candles"][0]
        for k in ["time", "open", "high", "low", "close", "volume"]:
            assert k in c0, f"missing key {k}"

    def test_spx_index(self, s):
        r = s.get(f"{BASE_URL}/api/chart/history", params={"symbol": "SPX", "interval": "1D"}, timeout=20)
        assert r.status_code == 200
        d = r.json()
        assert d["source"] == "yahoo"
        assert len(d["candles"]) > 50

    def test_bbca_indonesia(self, s):
        r = s.get(f"{BASE_URL}/api/chart/history", params={"symbol": "BBCA", "interval": "1D"}, timeout=20)
        assert r.status_code == 200
        d = r.json()
        assert len(d["candles"]) > 50, f"BBCA candles: {len(d['candles'])}"

    def test_eurusd_fx(self, s):
        r = s.get(f"{BASE_URL}/api/chart/history", params={"symbol": "EUR/USD", "interval": "1D"}, timeout=20)
        assert r.status_code == 200
        d = r.json()
        assert len(d["candles"]) > 50

    def test_btc_crypto_fallback_to_yahoo(self, s):
        r = s.get(f"{BASE_URL}/api/chart/history", params={"symbol": "BTCUSDT", "interval": "1h"}, timeout=25)
        assert r.status_code == 200
        d = r.json()
        # Bybit geo-blocked from pod -> should fallback to Yahoo
        # If Bybit happens to work, that's also acceptable; just check non-empty
        assert len(d["candles"]) >= 100, f"BTC candles: {len(d['candles'])} source={d.get('source')}"
        assert d["source"] in ("yahoo", "bybit")

    def test_gold_commodity(self, s):
        r = s.get(f"{BASE_URL}/api/chart/history", params={"symbol": "GC", "interval": "1D"}, timeout=20)
        assert r.status_code == 200
        d = r.json()
        assert len(d["candles"]) > 50

    def test_invalid_symbol(self, s):
        r = s.get(f"{BASE_URL}/api/chart/history", params={"symbol": "ZZZZNOTREAL", "interval": "1D"}, timeout=20)
        assert r.status_code == 200
        d = r.json()
        assert d["candles"] == [] or isinstance(d["candles"], list)


# ---------- Macro & Economics ----------
class TestMacro:
    def test_central_banks(self, s):
        r = s.get(f"{BASE_URL}/api/macro/central-banks", timeout=10)
        assert r.status_code == 200
        data = r.json()
        assert len(data) == 12, f"expected 12 CBs, got {len(data)}"
        first = data[0]
        assert "Federal Reserve" in first.get("name", ""), f"first={first}"
        assert abs(float(first.get("rate", 0)) - 4.5) < 0.01

    def test_yield_curve(self, s):
        r = s.get(f"{BASE_URL}/api/macro/yield-curve", timeout=10)
        assert r.status_code == 200
        d = r.json()
        assert "tenors" in d and len(d["tenors"]) == 9
        for k in ["spread_10y2y_bp", "spread_10y3m_bp", "inverted"]:
            assert k in d, f"missing key: {k}"

    def test_sovereign_yields(self, s):
        r = s.get(f"{BASE_URL}/api/macro/sovereign-yields", timeout=10)
        assert r.status_code == 200
        d = r.json()
        assert len(d) == 13
        for row in d:
            assert "yield" in row and "change_bp" in row

    def test_country_macro(self, s):
        r = s.get(f"{BASE_URL}/api/macro/country-macro", timeout=10)
        assert r.status_code == 200
        d = r.json()
        assert len(d) == 27
        for row in d:
            for k in ["gdp_usd_b", "gdp_yoy", "cpi_yoy", "unemp", "policy_rate"]:
                assert k in row, f"missing {k} in {row}"


# ---------- Light regression ----------
class TestRegression:
    @pytest.mark.parametrize("path", [
        "/api/market/indices",
        "/api/companies",
        "/api/bubbles/crypto",
        "/api/crypto/realtime",
        "/api/news",
        "/api/oil-rigs",
        "/api/heatmap/liquidations",
    ])
    def test_endpoint_ok(self, s, path):
        r = s.get(f"{BASE_URL}{path}", timeout=20)
        assert r.status_code == 200, f"{path} -> {r.status_code}"
        d = r.json()
        assert isinstance(d, list) and len(d) > 0, f"{path}: empty or wrong shape"
