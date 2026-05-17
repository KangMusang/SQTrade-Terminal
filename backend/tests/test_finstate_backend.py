"""Backend regression tests for Finstate Terminal API.
Covers market data, companies (global + Indonesian), oil rigs, news, crypto,
calendars, IPO / token launches, search, bubbles, heatmap, and auth guards.
"""
import os
import pytest
import requests

BASE_URL = os.environ.get(
    "REACT_APP_BACKEND_URL",
    "https://finstate-terminal.preview.emergentagent.com",
).rstrip("/")
API = f"{BASE_URL}/api"


@pytest.fixture(scope="session")
def client():
    s = requests.Session()
    s.headers.update({"Accept": "application/json"})
    return s


# ---------- Root ----------
def test_root(client):
    r = client.get(f"{API}/", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert data.get("service") == "Finstate Terminal"
    assert data.get("status") == "online"


# ---------- Market data ----------
def test_market_indices(client):
    r = client.get(f"{API}/market/indices", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) >= 14, f"expected >=14 world indices, got {len(data)}"
    sample = data[0]
    for k in ("symbol", "name", "change_pct"):
        assert k in sample, f"missing {k} in index payload"
    # Accept either `value` or `price` as the current level
    assert "value" in sample or "price" in sample, f"missing value/price: {list(sample.keys())}"


def test_market_fx(client):
    r = client.get(f"{API}/market/fx", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) >= 8


def test_market_commodities(client):
    r = client.get(f"{API}/market/commodities", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list) and len(data) > 0


def test_market_clocks(client):
    r = client.get(f"{API}/market/clocks", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) == 6


def test_market_indicators(client):
    r = client.get(f"{API}/market/indicators", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list) and len(data) > 0
    # Each indicator should at minimum have a name
    assert any("name" in d for d in data)


def test_market_movers(client):
    r = client.get(f"{API}/market/movers", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert "gainers" in data and "losers" in data
    assert len(data["gainers"]) == 8
    assert len(data["losers"]) == 8
    # gainer.change_pct must be >= last gainer; losers sorted by most-negative first
    assert data["gainers"][0]["change_pct"] >= data["gainers"][-1]["change_pct"]
    assert data["losers"][0]["change_pct"] <= data["losers"][-1]["change_pct"]


# ---------- Companies ----------
def test_companies_list_count(client):
    r = client.get(f"{API}/companies", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) == 40, f"expected 40 companies (20 global + 10 IDX + 10 extra), got {len(data)}"
    symbols = {c["symbol"] for c in data}
    # Spot-check that core global + IDX symbols exist
    for sym in ["AAPL", "MSFT", "BBCA", "BBRI", "BMRI", "TLKM", "ASII", "GOTO", "UNVR", "ICBP", "ANTM", "ADRO"]:
        assert sym in symbols, f"{sym} missing from /companies"


def test_company_detail_aapl(client):
    r = client.get(f"{API}/companies/AAPL", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert data["symbol"] == "AAPL"
    fin = data.get("financials") or {}
    for key in ("income_statement", "balance_sheet", "cash_flow"):
        assert key in fin, f"financials.{key} missing for AAPL"
    assert isinstance(data.get("stakeholders"), list)
    assert len(data["stakeholders"]) > 0


def test_company_detail_bbca(client):
    r = client.get(f"{API}/companies/BBCA", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert data["symbol"] == "BBCA"
    assert data.get("country", "").lower().startswith("indonesia") or data.get("exchange") in ("IDX", "JKSE")
    fin = data.get("financials") or {}
    for key in ("income_statement", "balance_sheet", "cash_flow"):
        assert key in fin
    assert isinstance(data.get("stakeholders"), list) and len(data["stakeholders"]) > 0


def test_company_detail_unknown(client):
    r = client.get(f"{API}/companies/ZZZZZZ", timeout=15)
    assert r.status_code == 404


# ---------- Oil rigs ----------
def test_oil_rigs(client):
    r = client.get(f"{API}/oil-rigs", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) == 47, f"expected 47 oil rigs, got {len(data)}"
    sample = data[0]
    for k in ("lat", "lng", "operator", "production_kbpd", "status"):
        assert k in sample, f"oil rig missing {k}"


# ---------- Heatmap / liquidations ----------
def test_heatmap_liquidations(client):
    r = client.get(f"{API}/heatmap/liquidations", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) == 25, f"expected 25 crypto liquidation rows, got {len(data)}"
    sample = data[0]
    # Accept several plausible key names
    assert "symbol" in sample or "asset" in sample
    keys = set(sample.keys())
    assert any(k in keys for k in ("longs", "longs_liquidated", "long", "longs_liquidated_m")), f"missing longs key, got {keys}"
    assert any(k in keys for k in ("shorts", "shorts_liquidated", "short", "shorts_liquidated_m")), f"missing shorts key, got {keys}"


# ---------- News ----------
def test_news(client):
    r = client.get(f"{API}/news", timeout=25)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list) and len(data) > 0
    sample = data[0]
    for k in ("title", "link", "source", "category", "published"):
        assert k in sample, f"news item missing {k}: keys={list(sample.keys())}"


# ---------- Economic calendar ----------
def test_economic_calendar(client):
    r = client.get(f"{API}/economic-calendar", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list) and len(data) > 0
    sample = data[0]
    for k in ("country", "event", "impact"):
        assert k in sample, f"calendar item missing {k}"
    # forecast/actual/previous should exist (may be None)
    for k in ("actual", "forecast", "previous"):
        assert k in sample


# ---------- Crypto ----------
def test_crypto_prices(client):
    r = client.get(f"{API}/crypto/prices", timeout=25)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    if len(data) == 0:
        pytest.skip("CoinGecko returned empty - external dependency unavailable")
    assert len(data) >= 40
    s = data[0]
    assert "symbol" in s and "current_price" in s


def test_crypto_stakeholders_all(client):
    r = client.get(f"{API}/crypto/stakeholders", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list) and len(data) > 0
    # Look for at least one entry with VC investors / founders / whitepaper
    enriched = [d for d in data if d.get("vc_investors") or d.get("founders") or d.get("whitepaper")]
    assert len(enriched) > 0, "no enriched crypto stakeholder entries found"


def test_crypto_stakeholders_btc(client):
    r = client.get(f"{API}/crypto/stakeholders/BTC", timeout=15)
    assert r.status_code == 200
    data = r.json()
    # BTC should have whitepaper / founders or vc info (vc info may be empty for BTC)
    assert "whitepaper" in data or "founders" in data or "name" in data


# ---------- Search ----------
def test_search_apple(client):
    r = client.get(f"{API}/search", params={"q": "apple"}, timeout=15)
    assert r.status_code == 200
    data = r.json()
    syms = [c["symbol"] for c in data.get("companies", [])]
    assert "AAPL" in syms


def test_search_btc(client):
    r = client.get(f"{API}/search", params={"q": "BTC"}, timeout=15)
    assert r.status_code == 200
    data = r.json()
    crypto_syms = [c["symbol"] for c in data.get("crypto", [])]
    assert "BTC" in crypto_syms


# ---------- Bubbles ----------
def test_bubbles_stocks(client):
    r = client.get(f"{API}/bubbles/stocks", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) == 40
    s = data[0]
    for k in ("symbol", "price", "change_pct", "market_cap"):
        assert k in s


def test_bubbles_crypto(client):
    r = client.get(f"{API}/bubbles/crypto", timeout=25)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    if len(data) == 0:
        pytest.skip("CoinGecko empty - external dependency unavailable")
    assert len(data) >= 50
    s = data[0]
    for k in ("symbol", "price", "change_pct", "market_cap"):
        assert k in s


# ---------- IPO & Token launches ----------
def test_ipo_calendar(client):
    r = client.get(f"{API}/ipo-calendar", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) == 12, f"expected 12 IPOs, got {len(data)}"
    names = " ".join((d.get("company", "") + " " + d.get("ticker", "")) for d in data).lower()
    for needle in ("stripe", "shein", "databricks"):
        assert needle in names, f"expected {needle} in IPO calendar"


def test_token_launches(client):
    r = client.get(f"{API}/token-launches", timeout=15)
    assert r.status_code == 200
    data = r.json()
    assert isinstance(data, list)
    assert len(data) == 10, f"expected 10 token launches, got {len(data)}"
    names = " ".join((d.get("name", "") + " " + d.get("symbol", "")) for d in data).lower()
    for needle in ("megaeth", "monad", "berachain"):
        assert needle in names, f"expected {needle} in token launches"


# ---------- Auth guards ----------
def test_auth_session_bad_id(client):
    r = client.post(f"{API}/auth/session", json={"session_id": "totally-invalid-xxxxxxxxx"}, timeout=15)
    assert r.status_code == 401, f"expected 401 for bad session, got {r.status_code} body={r.text[:200]}"


def test_auth_me_unauthenticated(client):
    # Use a fresh session without cookies
    fresh = requests.Session()
    r = fresh.get(f"{API}/auth/me", timeout=15)
    assert r.status_code == 401


def test_watchlist_requires_auth(client):
    fresh = requests.Session()
    r = fresh.get(f"{API}/watchlist", timeout=15)
    assert r.status_code == 401
