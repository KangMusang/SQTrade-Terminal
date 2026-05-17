"""
Iteration 6 tests:
- POST /api/ai/briefing (Claude Sonnet 4.5 + 5-min cache)
- GET /api/fear-greed/crypto, /api/fear-greed/stocks, /api/fear-greed/asset/{symbol}
- GET /api/companies/AAPL & /api/companies/BBCA (currency, index_name, FY2026E/FY2025A)
- Regression: existing endpoints still healthy.
"""
import os
import time
import pytest
import requests

BASE_URL = os.environ.get("REACT_APP_BACKEND_URL", "https://finstate-terminal.preview.emergentagent.com").rstrip("/")


@pytest.fixture(scope="module")
def api():
    s = requests.Session()
    s.headers.update({"Content-Type": "application/json"})
    return s


# ---------------- AI Briefing ----------------
class TestAIBriefing:
    def test_ai_briefing_first_call(self, api):
        r = api.post(f"{BASE_URL}/api/ai/briefing", json={}, timeout=30)
        assert r.status_code == 200, r.text
        data = r.json()
        assert "briefing" in data
        assert isinstance(data["briefing"], str)
        assert len(data["briefing"]) > 300, f"briefing too short: {len(data['briefing'])}"
        assert data.get("model") == "claude-sonnet-4-5", data.get("model")
        assert "ts" in data
        # Should contain Indonesian section labels
        body = data["briefing"].upper()
        for label in ["REGIME", "KEY MOVERS", "MACRO", "ACTION"]:
            assert label in body, f"missing section label {label} in briefing"
        # F&G context
        assert "fg_crypto" in data
        assert "fg_stocks" in data
        # save ts for cache test
        pytest.first_ts = data["ts"]

    def test_ai_briefing_cached_within_5min(self, api):
        time.sleep(1)
        r = api.post(f"{BASE_URL}/api/ai/briefing", json={}, timeout=30)
        assert r.status_code == 200
        data = r.json()
        assert data["ts"] == pytest.first_ts, "5-min cache not working — ts changed"


# ---------------- Fear & Greed ----------------
class TestFearGreed:
    def test_fg_crypto(self, api):
        r = api.get(f"{BASE_URL}/api/fear-greed/crypto", timeout=15)
        assert r.status_code == 200
        d = r.json()
        assert 0 <= int(d["value"]) <= 100
        assert isinstance(d["classification"], str) and d["classification"]
        assert d.get("source") == "alternative.me"
        assert isinstance(d.get("history", []), list)
        assert len(d["history"]) >= 5

    def test_fg_stocks(self, api):
        r = api.get(f"{BASE_URL}/api/fear-greed/stocks", timeout=15)
        assert r.status_code == 200
        d = r.json()
        assert 0 <= int(d["value"]) <= 100
        assert isinstance(d["classification"], str)
        comps = d.get("components", [])
        assert 4 <= len(comps) <= 6, f"components count = {len(comps)}"
        for c in comps:
            assert "name" in c and "value" in c

    def test_fg_asset_aapl(self, api):
        r = api.get(f"{BASE_URL}/api/fear-greed/asset/AAPL", timeout=15)
        assert r.status_code == 200
        d = r.json()
        assert d["symbol"] == "AAPL"
        assert d["kind"] == "stock"
        assert 0 <= int(d["value"]) <= 100
        assert "classification" in d
        assert "market_value" in d
        assert "components" in d

    def test_fg_asset_btc(self, api):
        r = api.get(f"{BASE_URL}/api/fear-greed/asset/BTC", timeout=15)
        assert r.status_code == 200
        d = r.json()
        assert d["symbol"] == "BTC"
        assert d["kind"] == "crypto"
        assert 0 <= int(d["value"]) <= 100
        assert "classification" in d
        assert "market_value" in d
        assert "market_classification" in d


# ---------------- Companies enrichment ----------------
class TestCompaniesEnrich:
    def test_aapl_has_usd_ndx_and_fy2026e(self, api):
        r = api.get(f"{BASE_URL}/api/companies/AAPL", timeout=15)
        assert r.status_code == 200
        d = r.json()
        assert d.get("currency") == "USD", d.get("currency")
        assert d.get("index_name") in ("NDX", "NASDAQ", "NDX 100", "NASDAQ-100"), d.get("index_name")
        inc = d.get("financials", {}).get("income_statement", [])
        periods = [row.get("period") for row in inc]
        assert "2026E" in periods, periods
        assert "2025A" in periods, periods
        assert "2024" in periods, periods

    def test_bbca_has_idr_jkse_and_idx(self, api):
        r = api.get(f"{BASE_URL}/api/companies/BBCA", timeout=15)
        assert r.status_code == 200
        d = r.json()
        assert d.get("currency") == "IDR", d.get("currency")
        assert d.get("index_name") == "JKSE", d.get("index_name")
        assert d.get("exchange") == "IDX", d.get("exchange")
        price = d.get("price") or d.get("last_price") or d.get("quote", {}).get("price")
        assert price is not None
        assert float(price) > 500, f"BBCA price {price} looks too low for IDR"
        inc = d.get("financials", {}).get("income_statement", [])
        periods = [row.get("period") for row in inc]
        assert "2026E" in periods
        assert "2025A" in periods

    def test_companies_list_has_40plus(self, api):
        r = api.get(f"{BASE_URL}/api/companies", timeout=15)
        assert r.status_code == 200
        items = r.json()
        if isinstance(items, dict) and "items" in items:
            items = items["items"]
        assert isinstance(items, list)
        assert len(items) >= 40, f"only {len(items)} companies"
        # spot-check enrichment on each (currency + index_name)
        with_currency = sum(1 for c in items if c.get("currency"))
        with_index = sum(1 for c in items if c.get("index_name"))
        assert with_currency == len(items), f"{with_currency}/{len(items)} have currency"
        assert with_index == len(items), f"{with_index}/{len(items)} have index_name"


# ---------------- Regression ----------------
REGRESSION = [
    "/api/market/indices",
    "/api/market/fx",
    "/api/market/commodities",
    "/api/market/movers",
    "/api/bubbles/crypto",
    "/api/crypto/realtime",
    "/api/crypto/stakeholders",
    "/api/macro/central-banks",
    "/api/macro/yield-curve",
    "/api/news",
    "/api/ipo-calendar",
    "/api/token-launches",
    "/api/heatmap/liquidations",
    "/api/oil-rigs",
    "/api/search?q=AAPL",
    "/api/chart/history?symbol=AAPL&interval=1d&limit=50",
]


@pytest.mark.parametrize("path", REGRESSION)
def test_regression_endpoint(api, path):
    r = api.get(f"{BASE_URL}{path}", timeout=20)
    assert r.status_code == 200, f"{path} -> {r.status_code}: {r.text[:200]}"
    # Ensure JSON parses
    try:
        r.json()
    except Exception as e:
        pytest.fail(f"{path} did not return JSON: {e}")
