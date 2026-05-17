from fastapi import FastAPI, APIRouter, HTTPException, Request, Response, Cookie, WebSocket, WebSocketDisconnect
from fastapi.responses import JSONResponse
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
import uuid
import asyncio
import requests
from pathlib import Path
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime, timezone, timedelta

from mock_data import (
    COMPANIES, OIL_RIGS, gen_liquidations, gen_calendar, NEWS_HEADLINES,
    CRYPTO_STAKEHOLDERS, INDICATORS, WORLD_INDICES, FX_PAIRS, COMMODITIES, WORLD_CLOCKS,
    STAKEHOLDERS_TEMPLATE, build_financials, _enrich_company,
)
from extra_data import INDONESIAN_STOCKS, EXTRA_GLOBAL, IPO_CALENDAR, TOKEN_LAUNCHES, CRYPTO_EXTENDED
from live_feeds import fetch_news, live_liquidations
from live_market import live_indices, live_fx, live_commodities, live_stock_quotes_bulk, live_stock_quote, STOCK_YH, INDICES_YH, FX_YH, COMMODITIES_YH, get_history
from crypto_stream import crypto_stream
from macro_panels import live_bonds, live_sectors, live_volatility, live_etfs
from fundamentals import fundamentals as yh_fundamentals

# Merge & enrich Indonesian / extra global companies (add financials + stakeholders if missing)
for c in INDONESIAN_STOCKS + EXTRA_GLOBAL:
    if "financials" not in c:
        c["financials"] = build_financials(c["market_cap"])
    if "stakeholders" not in c:
        c["stakeholders"] = [
            {**s, "value_b": round(c["market_cap"] * s["shares_pct"] / 100, 2),
             "shares_m": round(c["market_cap"] * 1000 * s["shares_pct"] / 100 / max(c["price"], 0.0001), 2)}
            for s in STAKEHOLDERS_TEMPLATE
        ]
    _enrich_company(c)  # adds currency, index_name, FY2025/FY2026E to financials

ALL_COMPANIES = COMPANIES + INDONESIAN_STOCKS + EXTRA_GLOBAL

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

app = FastAPI(title="SQTrade Terminal API")
api_router = APIRouter(prefix="/api")

# ---------- Models ----------
class User(BaseModel):
    user_id: str
    email: str
    name: str
    picture: Optional[str] = None

class WatchlistItem(BaseModel):
    symbol: str
    type: str  # stock | crypto | forex

# ---------- Auth helpers ----------
async def get_current_user(request: Request) -> Optional[User]:
    token = request.cookies.get("session_token")
    if not token:
        auth = request.headers.get("Authorization", "")
        if auth.startswith("Bearer "):
            token = auth.split(" ", 1)[1]
    if not token:
        return None
    session = await db.user_sessions.find_one({"session_token": token}, {"_id": 0})
    if not session:
        return None
    exp = session.get("expires_at")
    if isinstance(exp, str):
        exp = datetime.fromisoformat(exp)
    if exp and exp.tzinfo is None:
        exp = exp.replace(tzinfo=timezone.utc)
    if exp and exp < datetime.now(timezone.utc):
        return None
    user_doc = await db.users.find_one({"user_id": session["user_id"]}, {"_id": 0})
    if not user_doc:
        return None
    return User(**{k: user_doc.get(k) for k in ["user_id", "email", "name", "picture"]})

# ---------- Auth endpoints ----------
@api_router.post("/auth/session")
async def auth_session(request: Request, response: Response):
    """Exchange session_id from Emergent OAuth for session_token."""
    body = await request.json()
    session_id = body.get("session_id") or request.headers.get("X-Session-ID")
    if not session_id:
        raise HTTPException(status_code=400, detail="Missing session_id")
    try:
        r = requests.get(
            "https://demobackend.emergentagent.com/auth/v1/env/oauth/session-data",
            headers={"X-Session-ID": session_id}, timeout=10
        )
        if r.status_code != 200:
            raise HTTPException(status_code=401, detail="Invalid session")
        data = r.json()
    except requests.RequestException:
        raise HTTPException(status_code=502, detail="Auth provider error")

    email = data["email"]
    existing = await db.users.find_one({"email": email}, {"_id": 0})
    if existing:
        user_id = existing["user_id"]
        await db.users.update_one(
            {"user_id": user_id},
            {"$set": {"name": data["name"], "picture": data.get("picture")}}
        )
    else:
        user_id = f"user_{uuid.uuid4().hex[:12]}"
        await db.users.insert_one({
            "user_id": user_id,
            "email": email,
            "name": data["name"],
            "picture": data.get("picture"),
            "created_at": datetime.now(timezone.utc).isoformat(),
        })

    session_token = data["session_token"]
    expires_at = datetime.now(timezone.utc) + timedelta(days=7)
    await db.user_sessions.insert_one({
        "user_id": user_id,
        "session_token": session_token,
        "expires_at": expires_at.isoformat(),
        "created_at": datetime.now(timezone.utc).isoformat(),
    })

    response.set_cookie(
        key="session_token", value=session_token,
        httponly=True, secure=True, samesite="none",
        path="/", max_age=7 * 24 * 3600
    )
    return {"user_id": user_id, "email": email, "name": data["name"], "picture": data.get("picture")}

@api_router.get("/auth/me")
async def auth_me(request: Request):
    user = await get_current_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    return user.model_dump()

@api_router.post("/auth/logout")
async def auth_logout(request: Request, response: Response):
    token = request.cookies.get("session_token")
    if token:
        await db.user_sessions.delete_many({"session_token": token})
    response.delete_cookie("session_token", path="/", samesite="none", secure=True)
    return {"ok": True}

# ---------- Market data endpoints (public) ----------
@api_router.get("/")
async def root():
    return {"service": "SQTrade Terminal", "status": "online"}

@api_router.get("/market/indices")
async def market_indices():
    live = live_indices()
    if live:
        return live
    return WORLD_INDICES

@api_router.get("/market/fx")
async def market_fx():
    live = live_fx()
    if live:
        return live
    return FX_PAIRS

@api_router.get("/market/commodities")
async def market_commodities():
    live = live_commodities()
    if live:
        return live
    return COMMODITIES

@api_router.get("/market/clocks")
async def market_clocks():
    return WORLD_CLOCKS

@api_router.get("/market/indicators")
async def market_indicators():
    return INDICATORS

# ---------- Macro panels ----------
@api_router.get("/market/bonds")
async def market_bonds():
    return live_bonds()

@api_router.get("/market/sectors")
async def market_sectors():
    return live_sectors()

@api_router.get("/market/volatility")
async def market_volatility():
    return live_volatility()

@api_router.get("/market/etfs")
async def market_etfs():
    return live_etfs()

@api_router.get("/market/breadth")
async def market_breadth():
    """Compute advancers/decliners ratio from our universe."""
    syms = [c["symbol"] for c in ALL_COMPANIES]
    live = live_stock_quotes_bulk(syms)
    adv, dec, unch = 0, 0, 0
    total_vol = 0
    for c in ALL_COMPANIES:
        d = live.get(c["symbol"])
        chg = d["change_pct"] if d else c["change_pct"]
        v = (d.get("volume") if d else 0) or c.get("volume", 0)
        total_vol += v
        if chg > 0.05:
            adv += 1
        elif chg < -0.05:
            dec += 1
        else:
            unch += 1
    return {
        "advancers": adv, "decliners": dec, "unchanged": unch,
        "ad_ratio": round(adv / max(dec, 1), 2),
        "total_volume": total_vol,
    }

@api_router.get("/market/movers")
async def market_movers():
    syms = [c["symbol"] for c in ALL_COMPANIES]
    live = live_stock_quotes_bulk(syms)
    enriched = []
    for c in ALL_COMPANIES:
        d = live.get(c["symbol"])
        if d:
            enriched.append({**c, "price": d["price"], "change": d["change"], "change_pct": d["change_pct"], "volume": d.get("volume") or c["volume"]})
        else:
            enriched.append(c)
    sorted_by_chg = sorted(enriched, key=lambda c: c["change_pct"], reverse=True)
    return {
        "gainers": [{"symbol": c["symbol"], "name": c["name"], "price": c["price"], "change": c["change"], "change_pct": c["change_pct"], "volume": c["volume"]} for c in sorted_by_chg[:8]],
        "losers": [{"symbol": c["symbol"], "name": c["name"], "price": c["price"], "change": c["change"], "change_pct": c["change_pct"], "volume": c["volume"]} for c in sorted_by_chg[-8:][::-1]],
    }

# ---------- Companies ----------
@api_router.get("/companies")
async def list_companies():
    syms = [c["symbol"] for c in ALL_COMPANIES]
    live = live_stock_quotes_bulk(syms)
    out = []
    for c in ALL_COMPANIES:
        d = live.get(c["symbol"])
        out.append({
            "symbol": c["symbol"], "name": c["name"], "sector": c["sector"], "industry": c["industry"],
            "country": c["country"], "exchange": c.get("exchange"),
            "currency": c.get("currency", "USD"),
            "index_name": c.get("index_name", "—"),
            "price": d["price"] if d else c["price"],
            "change": d["change"] if d else c["change"],
            "change_pct": d["change_pct"] if d else c["change_pct"],
            "market_cap": c["market_cap"], "pe": c["pe"],
            "volume": (d.get("volume") if d else c["volume"]) or c["volume"],
            "live": bool(d),
        })
    return out

@api_router.get("/companies/{symbol}")
async def company_detail(symbol: str):
    sym = symbol.upper()
    for c in ALL_COMPANIES:
        if c["symbol"] == sym:
            d = live_stock_quote(sym)
            if d:
                return {**c, "price": d["price"], "change": d["change"], "change_pct": d["change_pct"], "volume": d.get("volume") or c["volume"], "live": True}
            return c
    raise HTTPException(status_code=404, detail="Company not found")

# ---------- Global Search ----------
@api_router.get("/search")
async def search(q: str = ""):
    q = (q or "").strip().upper()
    if not q:
        return {"companies": [], "crypto": [], "ipos": [], "tokens": []}
    cmp_matches = [
        {"symbol": c["symbol"], "name": c["name"], "type": "stock", "exchange": c.get("exchange"), "country": c.get("country")}
        for c in ALL_COMPANIES if q in c["symbol"] or q in c["name"].upper()
    ][:20]
    crypto_matches = [
        {"symbol": s, "name": v["name"], "type": "crypto"}
        for s, v in CRYPTO_EXTENDED.items() if q in s or q in v["name"].upper()
    ][:20]
    ipo_matches = [
        {"symbol": i["ticker"], "name": i["company"], "type": "ipo", "date": i["expected_date"]}
        for i in IPO_CALENDAR if q in i["ticker"].upper() or q in i["company"].upper()
    ][:10]
    token_matches = [
        {"symbol": t["symbol"], "name": t["name"], "type": "token", "date": t["launch_date"]}
        for t in TOKEN_LAUNCHES if q in t["symbol"].upper() or q in t["name"].upper()
    ][:10]
    return {"companies": cmp_matches, "crypto": crypto_matches, "ipos": ipo_matches, "tokens": token_matches}

# ---------- Fear & Greed Index ----------
_FG_CACHE = {"crypto": {"ts": 0, "data": None}, "stocks": {"ts": 0, "data": None}}

def _fetch_crypto_fg():
    """alternative.me Crypto Fear & Greed Index — free, no API key."""
    import time as _t
    bucket = _FG_CACHE["crypto"]
    if bucket["data"] and (_t.time() - bucket["ts"]) < 600:  # 10min cache
        return bucket["data"]
    try:
        r = requests.get("https://api.alternative.me/fng/?limit=8", timeout=6)
        if r.status_code == 200:
            j = r.json()
            rows = j.get("data", []) or []
            if rows:
                latest = rows[0]
                series = [{"date": x.get("timestamp"), "value": int(x.get("value", 0)), "classification": x.get("value_classification", "")} for x in rows]
                payload = {
                    "value": int(latest.get("value", 0)),
                    "classification": latest.get("value_classification", ""),
                    "source": "alternative.me",
                    "updated": latest.get("timestamp"),
                    "history": series,
                }
                bucket["ts"] = _t.time()
                bucket["data"] = payload
                return payload
    except Exception:
        pass
    # fallback: derive from market breadth (red/green count among top crypto)
    snap = crypto_stream.snapshot()
    if snap:
        greens = sum(1 for s in snap if (s.get("change_pct") or 0) >= 0)
        ratio = (greens / len(snap)) if snap else 0.5
        val = int(15 + ratio * 70)  # 15..85
        cls = "Extreme Fear" if val < 25 else "Fear" if val < 45 else "Neutral" if val < 55 else "Greed" if val < 75 else "Extreme Greed"
        return {"value": val, "classification": cls, "source": "derived", "updated": None, "history": []}
    return {"value": 50, "classification": "Neutral", "source": "fallback", "updated": None, "history": []}


def _compute_stocks_fg():
    """Derive a stock Fear & Greed score from current market indices + breadth."""
    import time as _t
    bucket = _FG_CACHE["stocks"]
    if bucket["data"] and (_t.time() - bucket["ts"]) < 300:
        return bucket["data"]
    indices = live_indices()
    bonds = _live_bonds_for_curve()
    breadth = (live_sectors() or [])
    # 7 sub-components, each 0..100
    parts = []
    if indices:
        avg = sum(i["change_pct"] for i in indices) / len(indices)
        parts.append(("Index Momentum", max(0, min(100, 50 + avg * 18))))
    if breadth:
        greens = sum(1 for s in breadth if s["change_pct"] >= 0)
        parts.append(("Market Breadth", round(greens / len(breadth) * 100, 1)))
    vol = live_volatility() or []
    vix = next((v["price"] for v in vol if v["symbol"] == "VIX"), None)
    if vix is not None:
        parts.append(("Volatility (VIX)", max(0, min(100, 100 - (vix - 10) * 5))))
    if bonds:
        ten = next((b["yield"] for b in bonds if "10Y" in b["symbol"]), None)
        two = next((b["yield"] for b in bonds if "2Y" in b["symbol"]), None)
        if ten and two:
            spread = ten - two
            parts.append(("Yield Curve", max(0, min(100, 55 + spread * 12))))
    movers = []
    try:
        from extra_data import INDONESIAN_STOCKS as _ID  # noqa
    except Exception:
        pass
    movers_all = [c for c in ALL_COMPANIES]
    if movers_all:
        gain = sum(1 for c in movers_all if c.get("change_pct", 0) > 0)
        parts.append(("Equity Breadth", round(gain / len(movers_all) * 100, 1)))
    # Average
    val = round(sum(p[1] for p in parts) / max(len(parts), 1))
    cls = "Extreme Fear" if val < 25 else "Fear" if val < 45 else "Neutral" if val < 55 else "Greed" if val < 75 else "Extreme Greed"
    payload = {"value": val, "classification": cls, "source": "SQT-derived",
               "components": [{"name": p[0], "value": round(p[1], 1)} for p in parts],
               "updated": None, "history": []}
    bucket["ts"] = _t.time()
    bucket["data"] = payload
    return payload


@api_router.get("/fear-greed/{kind}")
async def fear_greed(kind: str = "crypto"):
    k = (kind or "crypto").lower()
    if k == "crypto":
        return _fetch_crypto_fg()
    return _compute_stocks_fg()


@api_router.get("/fear-greed/asset/{symbol}")
async def fear_greed_asset(symbol: str):
    """Fear & Greed scoped to a particular asset. Stocks use derived score scaled by the asset's momentum.
    Crypto uses the global crypto FG biased by the asset's 24h change.
    """
    s = symbol.upper()
    # Stock?
    asset = next((c for c in ALL_COMPANIES if c["symbol"] == s), None)
    if asset:
        base = _compute_stocks_fg()
        live = live_stock_quote(s) or {}
        ch = (live.get("change_pct") or asset.get("change_pct") or 0)
        # bias asset score by ±20 based on its momentum
        val = max(0, min(100, round(base["value"] + ch * 4)))
        cls = "Extreme Fear" if val < 25 else "Fear" if val < 45 else "Neutral" if val < 55 else "Greed" if val < 75 else "Extreme Greed"
        return {"symbol": s, "kind": "stock", "value": val, "classification": cls,
                "market_value": base["value"], "market_classification": base["classification"],
                "components": base.get("components", [])}
    # Crypto
    fg = _fetch_crypto_fg()
    snap = crypto_stream.snapshot()
    tick = next((t for t in snap if (t.get("symbol") or "").upper() == s or (t.get("symbol") or "").upper() == s + "USDT"), None)
    ch = (tick or {}).get("change_pct") or 0
    val = max(0, min(100, round(fg["value"] + ch * 2.5)))
    cls = "Extreme Fear" if val < 25 else "Fear" if val < 45 else "Neutral" if val < 55 else "Greed" if val < 75 else "Extreme Greed"
    return {"symbol": s, "kind": "crypto", "value": val, "classification": cls,
            "market_value": fg["value"], "market_classification": fg["classification"]}


# ---------- AI Market Briefing (Claude Sonnet 4.5 via Emergent LLM key) ----------
_BRIEFING_CACHE = {"ts": 0, "data": None}

@api_router.post("/ai/briefing")
async def ai_briefing(payload: Optional[Dict[str, Any]] = None):
    """Generate an Indonesian-language Bloomberg-style market briefing using Claude Sonnet 4.5.
    Cached for 5 minutes to keep token cost low.
    """
    import time as _t
    if _BRIEFING_CACHE["data"] and (_t.time() - _BRIEFING_CACHE["ts"]) < 300:
        return _BRIEFING_CACHE["data"]
    try:
        from emergentintegrations.llm.chat import LlmChat, UserMessage
    except Exception as e:
        return {"briefing": "AI service belum siap.", "error": str(e), "ts": _t.time()}

    api_key = os.environ.get("EMERGENT_LLM_KEY")
    if not api_key:
        return {"briefing": "AI key tidak terkonfigurasi.", "ts": _t.time()}

    # Build context from current market snapshots
    idx = live_indices()[:6]
    fx = live_fx()[:4]
    cmd = live_commodities()[:4]
    try:
        movers_data = await market_movers()
    except Exception:
        movers_data = {"gainers": [], "losers": []}
    bonds = _live_bonds_for_curve()
    fg_c = _fetch_crypto_fg()
    fg_s = _compute_stocks_fg()
    bubbles_top = []
    try:
        import asyncio as _aio  # noqa
        # quickly grab snapshot for crypto top movers
        snap = crypto_stream.snapshot()[:8]
        bubbles_top = [{"sym": (s.get("symbol") or "").upper(), "ch": round(s.get("change_pct") or 0, 2)} for s in snap if s.get("symbol")]
    except Exception:
        pass

    context = {
        "indices": [{"sym": i.get("symbol"), "price": i.get("price"), "chg%": i.get("change_pct")} for i in idx],
        "fx": [{"pair": f.get("pair") or f.get("symbol"), "rate": f.get("price"), "chg%": f.get("change_pct")} for f in fx],
        "commodities": [{"sym": c.get("symbol"), "name": c.get("name"), "price": c.get("price"), "chg%": c.get("change_pct")} for c in cmd],
        "top_gainers": [{"sym": m.get("symbol"), "chg%": m.get("change_pct")} for m in (movers_data.get("gainers") or [])[:5]],
        "top_losers": [{"sym": m.get("symbol"), "chg%": m.get("change_pct")} for m in (movers_data.get("losers") or [])[:5]],
        "bonds": [{"sym": b.get("symbol"), "yield": b.get("yield")} for b in (bonds or [])[:4]],
        "crypto_top_movers": bubbles_top,
        "fg_crypto": {"v": fg_c["value"], "cls": fg_c["classification"]},
        "fg_stocks": {"v": fg_s["value"], "cls": fg_s["classification"]},
    }

    import json as _json
    system_msg = (
        "Anda adalah analis pasar finansial profesional gaya Bloomberg Terminal. "
        "Tulis briefing pasar harian dalam Bahasa Indonesia, ringkas (maksimum 220 kata), "
        "menggunakan istilah finansial yang tepat. Struktur output:\n"
        "1) **REGIME** – satu kalimat tentang regime pasar saat ini.\n"
        "2) **KEY MOVERS** – 2-3 movers paling penting hari ini.\n"
        "3) **MACRO SIGNAL** – satu paragraf tentang signal makro (yield/komoditas/FX).\n"
        "4) **ACTION IDEAS** – 2-3 ide aksi (tradeable, bukan saran investasi).\n"
        "Gunakan markdown ringan (**bold**, bullets). JANGAN gunakan emoji."
    )
    try:
        chat = LlmChat(api_key=api_key, session_id=f"briefing-{int(_t.time())}",
                       system_message=system_msg).with_model("anthropic", "claude-sonnet-4-5-20250929")
        user_msg = UserMessage(text=f"Data pasar saat ini (JSON):\n{_json.dumps(context, indent=2)}\n\nTulis briefing Anda sekarang.")
        reply = await chat.send_message(user_msg)
        out = {"briefing": str(reply), "model": "claude-sonnet-4-5", "ts": _t.time(),
               "fg_crypto": fg_c["value"], "fg_stocks": fg_s["value"]}
        _BRIEFING_CACHE["ts"] = _t.time()
        _BRIEFING_CACHE["data"] = out
        _BRIEFING_CACHE["last_good"] = out  # keep last good copy
        return out
    except Exception as e:
        err = str(e)
        # Friendly fallback. Prefer last-good cached briefing (any age) over a raw error.
        if "budget" in err.lower():
            note = ("**AI MARKET BRIEFING SEMENTARA TIDAK TERSEDIA**\n\n"
                    "Universal LLM key Anda telah mencapai limit budget. "
                    "Silakan top-up balance via Profile → Universal Key → Add Balance. "
                    "Briefing terakhir tersedia ditampilkan di bawah ini (cached).")
        else:
            note = "**AI MARKET BRIEFING SEMENTARA TIDAK TERSEDIA**\n\nLayanan AI mengalami gangguan. Mohon coba lagi sebentar."
        last_good = _BRIEFING_CACHE.get("last_good")
        if last_good:
            return {**last_good, "briefing": note + "\n\n---\n\n" + last_good["briefing"], "stale": True}
        # Static derived fallback so the panel never shows raw error
        idx_up = sum(1 for i in idx if (i.get("change_pct") or 0) > 0)
        regime = "Risk-on" if idx_up >= len(idx) / 2 else "Risk-off"
        static = (f"{note}\n\n"
                  f"**REGIME** — {regime} dengan F&G Crypto {fg_c['value']} ({fg_c['classification']}) dan F&G Stocks {fg_s['value']} ({fg_s['classification']}).\n\n"
                  "**KEY MOVERS** — silakan cek panel Top Movers & Bubbles.\n\n"
                  "**MACRO SIGNAL** — lihat panel US Treasury Yields & Macro.\n\n"
                  "**ACTION IDEAS** — gunakan modul Portfolio & Heatmap untuk eksekusi.")
        return {"briefing": static, "model": "fallback", "ts": _t.time(), "stale": True}

# ---------- Bubbles (BanterBubbles style) ----------
@api_router.get("/bubbles/stocks")
async def bubbles_stocks():
    return [{
        "symbol": c["symbol"], "name": c["name"], "price": c["price"],
        "change_pct": c["change_pct"], "market_cap": c["market_cap"],
        "sector": c["sector"], "country": c.get("country"),
    } for c in ALL_COMPANIES]

@api_router.get("/bubbles/crypto")
async def bubbles_crypto(period: str = "24h"):
    """Top crypto bubbles. period = 1h | 24h | 7d | 30d (uses CoinGecko percentage_change fields)."""
    period_map = {"1h": "price_change_percentage_1h_in_currency",
                  "24h": "price_change_percentage_24h_in_currency",
                  "7d": "price_change_percentage_7d_in_currency",
                  "30d": "price_change_percentage_30d_in_currency"}
    pct_key = period_map.get(period, period_map["24h"])
    # fetch with multiple percentage windows
    try:
        r = requests.get(
            "https://api.coingecko.com/api/v3/coins/markets",
            params={"vs_currency": "usd", "order": "market_cap_desc", "per_page": 100, "page": 1,
                    "sparkline": "false", "price_change_percentage": "1h,24h,7d,30d"},
            headers={"User-Agent": "SQTradeTerminal/1.0", "Accept": "application/json"},
            timeout=10,
        )
        cg_list = r.json() if r.status_code == 200 else []
    except requests.RequestException:
        cg_list = []
    if not cg_list:
        cg_list = _coingecko_markets(100)

    rt = {x["symbol"]: x for x in crypto_stream.snapshot()}
    out = []
    for c in cg_list:
        sym = (c.get("symbol") or "").upper()
        price = c.get("current_price")
        if price is None:
            continue
        t = rt.get(sym)
        # For 24h, prefer realtime from Bybit; for other periods use CoinGecko field
        chg = (t["change_pct"] if (t and period == "24h") else c.get(pct_key, c.get("price_change_percentage_24h")))
        out.append({
            "symbol": sym,
            "name": c.get("name"),
            "price": t["price"] if t else price,
            "change_pct": chg if chg is not None else 0,
            "change_pct_1h": c.get("price_change_percentage_1h_in_currency"),
            "change_pct_24h": c.get("price_change_percentage_24h_in_currency"),
            "change_pct_7d": c.get("price_change_percentage_7d_in_currency"),
            "change_pct_30d": c.get("price_change_percentage_30d_in_currency"),
            "market_cap": (c.get("market_cap") or 0) / 1e9,
            "volume_24h": (c.get("total_volume") or 0) / 1e9,
            "image": c.get("image"),
            "rank": c.get("market_cap_rank"),
        })
    # Resilience: if CoinGecko under-delivered (rate-limited), merge in Bybit WS tickers.
    if len(out) < 80:
        existing = {o["symbol"] for o in out}
        for t in crypto_stream.snapshot():
            sym = (t.get("symbol") or "").upper()
            if not sym or sym in existing:
                continue
            price = t.get("price"); chg = t.get("change_pct")
            if price is None or chg is None:
                continue
            out.append({
                "symbol": sym, "name": sym.replace("USDT", ""), "price": price,
                "change_pct": chg, "change_pct_1h": None, "change_pct_24h": chg,
                "change_pct_7d": None, "change_pct_30d": None,
                "market_cap": 0, "volume_24h": (t.get("turnover_24h") or 0) / 1e9,
                "image": None, "rank": None,
            })
            existing.add(sym)
            if len(out) >= 120: break
    return out

# ---------- IPO & Token Launches ----------
@api_router.get("/ipo-calendar")
async def ipo_calendar():
    return IPO_CALENDAR

@api_router.get("/token-launches")
async def token_launches():
    return TOKEN_LAUNCHES

# ---------- Oil Rigs ----------
@api_router.get("/oil-rigs")
async def oil_rigs():
    return OIL_RIGS


# ---------- 8 New Bloomberg Modules ----------
from intel_data import (
    get_pipelines, get_refineries, get_weather_events,
    get_supply_chain, get_commodity_fundamentals,
    get_ma_deals, get_corporate_actions,
    get_ownership, get_all_holders, get_holder_detail,
)

@api_router.get("/infrastructure/pipelines")
async def infra_pipelines():
    return get_pipelines()

@api_router.get("/infrastructure/refineries")
async def infra_refineries():
    return get_refineries()

@api_router.get("/weather/events")
async def weather_events():
    return get_weather_events()

@api_router.get("/supply-chain")
async def supply_chain_list():
    return {"available_symbols": get_supply_chain()}

@api_router.get("/supply-chain/{symbol}")
async def supply_chain_detail(symbol: str):
    d = get_supply_chain(symbol)
    if not d:
        return {"company": None, "suppliers": []}
    return d

@api_router.get("/commodities/fundamentals")
async def commodities_fundamentals():
    return get_commodity_fundamentals()

@api_router.get("/ma/deals")
async def ma_deals():
    return get_ma_deals()

@api_router.get("/corporate-actions")
async def corporate_actions():
    return get_corporate_actions()

@api_router.get("/ownership/{symbol}")
async def ownership(symbol: str):
    d = get_ownership(symbol)
    if not d:
        return {"shares_outstanding_b": 0, "summary": {}, "top_institutional": [], "insiders": []}
    return d

@api_router.get("/holders")
async def holders():
    return get_all_holders()

@api_router.get("/holders/{name}")
async def holder_detail(name: str):
    d = get_holder_detail(name)
    if not d:
        return {"name": name, "top_holdings": []}
    return d


# ---------- Persisted Portfolio & Watchlist (MongoDB) ----------
def _user_key(request: Request):
    """Use the X-SQT-User header (set by frontend from EmailGate sessionStorage) as the user key."""
    return (request.headers.get("X-SQT-User") or "anon").lower().strip()

@api_router.get("/portfolio")
async def get_portfolio(request: Request):
    uk = _user_key(request)
    pos = await db.portfolios.find({"user": uk}, {"_id": 0}).to_list(length=1000)
    wl = await db.watchlists.find({"user": uk}, {"_id": 0}).to_list(length=1000)
    return {"positions": pos, "watchlist": [w["symbol"] for w in wl]}

class Position(BaseModel):
    id: Optional[str] = None
    symbol: str
    asset_type: str = "stock"  # stock | crypto
    qty: float
    avg_cost: float
    note: Optional[str] = None

@api_router.post("/portfolio/positions")
async def add_position(p: Position, request: Request):
    uk = _user_key(request)
    doc = p.model_dump()
    doc["id"] = doc.get("id") or str(uuid.uuid4())
    doc["user"] = uk
    doc["created_at"] = datetime.now(timezone.utc).isoformat()
    await db.portfolios.insert_one(doc)
    doc.pop("_id", None)
    return doc

@api_router.delete("/portfolio/positions/{pos_id}")
async def remove_position(pos_id: str, request: Request):
    uk = _user_key(request)
    r = await db.portfolios.delete_one({"user": uk, "id": pos_id})
    return {"deleted": r.deleted_count}

class WatchItem(BaseModel):
    symbol: str
    asset_type: str = "crypto"

@api_router.post("/portfolio/watchlist")
async def add_watch(item: WatchItem, request: Request):
    uk = _user_key(request)
    sym = item.symbol.upper().strip()
    if not sym:
        return {"ok": False, "error": "empty symbol"}
    await db.watchlists.update_one(
        {"user": uk, "symbol": sym},
        {"$set": {"user": uk, "symbol": sym, "asset_type": item.asset_type, "added_at": datetime.now(timezone.utc).isoformat()}},
        upsert=True,
    )
    return {"ok": True, "symbol": sym}

@api_router.delete("/portfolio/watchlist/{symbol}")
async def remove_watch(symbol: str, request: Request):
    uk = _user_key(request)
    r = await db.watchlists.delete_one({"user": uk, "symbol": symbol.upper()})
    return {"deleted": r.deleted_count}


# ---------- Heatmaps / liquidations (live-ish) ----------
@api_router.get("/heatmap/liquidations")
async def heatmap_liquidations():
    return live_liquidations()

# ---------- News + Calendar ----------
@api_router.get("/news")
async def news():
    items = fetch_news()
    if items:
        return items
    # fallback to mock if RSS fails
    return [{**n, "published": datetime.now(timezone.utc).isoformat()} for n in NEWS_HEADLINES]

@api_router.get("/economic-calendar")
async def economic_calendar():
    return gen_calendar()


# ---------- Macro & Economics ----------
from macro_economics import get_central_banks, get_yield_curve, get_sovereign_yields, get_country_macro
from live_market import live_stock_quotes_bulk as _lq  # alias to silence linter
from macro_panels import live_bonds as _live_bonds_for_curve


@api_router.get("/macro/central-banks")
async def macro_central_banks():
    return get_central_banks()


@api_router.get("/macro/yield-curve")
async def macro_yield_curve():
    """US yield curve with live overlay for 2Y/5Y/10Y/30Y from macro_panels.live_bonds."""
    bonds = _live_bonds_for_curve()
    live_map = {}
    for b in bonds:
        # symbol mapping: "US 2Y" -> "2Y" etc. (^IRX gives 13W not 2Y, so we keep curated 2Y baseline)
        # We overlay 5Y, 10Y, 30Y from ^FVX/^TNX/^TYX
        sym = b["symbol"].replace("US ", "")
        live_map[sym] = b["yield"]
    return get_yield_curve(live_map)


@api_router.get("/macro/sovereign-yields")
async def macro_sovereign_yields():
    return get_sovereign_yields()


@api_router.get("/macro/country-macro")
async def macro_country_macro():
    return get_country_macro()

import time as _time

# Backup snapshot data (used when CoinGecko rate-limits us)
_CG_BACKUP = [
    {"id": "bitcoin", "symbol": "btc", "name": "Bitcoin", "current_price": 95420, "market_cap": 1885000000000, "total_volume": 42000000000, "price_change_percentage_24h": 1.42, "image": "https://coin-images.coingecko.com/coins/images/1/large/bitcoin.png"},
    {"id": "ethereum", "symbol": "eth", "name": "Ethereum", "current_price": 3402, "market_cap": 410000000000, "total_volume": 21000000000, "price_change_percentage_24h": 2.10, "image": "https://coin-images.coingecko.com/coins/images/279/large/ethereum.png"},
    {"id": "tether", "symbol": "usdt", "name": "Tether", "current_price": 1.00, "market_cap": 138000000000, "total_volume": 75000000000, "price_change_percentage_24h": 0.02, "image": ""},
    {"id": "binancecoin", "symbol": "bnb", "name": "BNB", "current_price": 632, "market_cap": 91000000000, "total_volume": 1800000000, "price_change_percentage_24h": -0.83, "image": ""},
    {"id": "solana", "symbol": "sol", "name": "Solana", "current_price": 198, "market_cap": 93000000000, "total_volume": 3800000000, "price_change_percentage_24h": 3.42, "image": ""},
    {"id": "ripple", "symbol": "xrp", "name": "XRP", "current_price": 2.34, "market_cap": 131000000000, "total_volume": 4200000000, "price_change_percentage_24h": -1.20, "image": ""},
    {"id": "usd-coin", "symbol": "usdc", "name": "USDC", "current_price": 1.00, "market_cap": 42000000000, "total_volume": 8200000000, "price_change_percentage_24h": 0.01, "image": ""},
    {"id": "dogecoin", "symbol": "doge", "name": "Dogecoin", "current_price": 0.34, "market_cap": 50000000000, "total_volume": 2400000000, "price_change_percentage_24h": 5.42, "image": ""},
    {"id": "cardano", "symbol": "ada", "name": "Cardano", "current_price": 0.92, "market_cap": 33000000000, "total_volume": 1100000000, "price_change_percentage_24h": -0.45, "image": ""},
    {"id": "tron", "symbol": "trx", "name": "TRON", "current_price": 0.29, "market_cap": 24000000000, "total_volume": 480000000, "price_change_percentage_24h": 0.85, "image": ""},
    {"id": "avalanche-2", "symbol": "avax", "name": "Avalanche", "current_price": 38.4, "market_cap": 15800000000, "total_volume": 720000000, "price_change_percentage_24h": 4.20, "image": ""},
    {"id": "chainlink", "symbol": "link", "name": "Chainlink", "current_price": 22.8, "market_cap": 14000000000, "total_volume": 820000000, "price_change_percentage_24h": 2.10, "image": ""},
    {"id": "polkadot", "symbol": "dot", "name": "Polkadot", "current_price": 7.20, "market_cap": 10500000000, "total_volume": 320000000, "price_change_percentage_24h": -1.42, "image": ""},
    {"id": "sui", "symbol": "sui", "name": "Sui", "current_price": 3.40, "market_cap": 10700000000, "total_volume": 1200000000, "price_change_percentage_24h": 6.42, "image": ""},
    {"id": "near", "symbol": "near", "name": "NEAR Protocol", "current_price": 5.20, "market_cap": 5800000000, "total_volume": 320000000, "price_change_percentage_24h": -2.10, "image": ""},
    {"id": "litecoin", "symbol": "ltc", "name": "Litecoin", "current_price": 105, "market_cap": 7900000000, "total_volume": 540000000, "price_change_percentage_24h": 1.80, "image": ""},
    {"id": "shiba-inu", "symbol": "shib", "name": "Shiba Inu", "current_price": 0.000024, "market_cap": 14500000000, "total_volume": 580000000, "price_change_percentage_24h": -3.42, "image": ""},
    {"id": "internet-computer", "symbol": "icp", "name": "Internet Computer", "current_price": 8.40, "market_cap": 4000000000, "total_volume": 95000000, "price_change_percentage_24h": 4.10, "image": ""},
    {"id": "uniswap", "symbol": "uni", "name": "Uniswap", "current_price": 13.4, "market_cap": 8000000000, "total_volume": 280000000, "price_change_percentage_24h": -0.82, "image": ""},
    {"id": "stellar", "symbol": "xlm", "name": "Stellar", "current_price": 0.42, "market_cap": 12500000000, "total_volume": 320000000, "price_change_percentage_24h": 2.85, "image": ""},
]

_cg_cache = {}

def _coingecko_markets(per_page=50):
    """Cached fetch of CoinGecko markets (5min TTL). Falls back to backup snapshot if rate-limited."""
    key = "prices_50" if per_page <= 50 else "bubbles_100"
    bucket = _cg_cache.setdefault(key, {"ts": 0, "data": None})
    if bucket["data"] and (_time.time() - bucket["ts"]) < 300:
        return bucket["data"]
    try:
        r = requests.get(
            "https://api.coingecko.com/api/v3/coins/markets",
            params={"vs_currency": "usd", "order": "market_cap_desc", "per_page": per_page, "page": 1, "sparkline": "false", "price_change_percentage": "24h"},
            headers={"User-Agent": "SQTradeTerminal/1.0", "Accept": "application/json"},
            timeout=10
        )
        if r.status_code == 200:
            bucket["data"] = r.json()
            bucket["ts"] = _time.time()
            return bucket["data"]
    except requests.RequestException:
        pass
    # If we have stale cache, keep using it
    if bucket["data"]:
        return bucket["data"]
    # Last resort: backup snapshot
    return _CG_BACKUP[:per_page]

# ---------- Crypto ----------
@api_router.get("/crypto/prices")
async def crypto_prices():
    """Proxy CoinGecko top markets (cached 5min, backup snapshot when rate-limited)."""
    return _coingecko_markets(50)

@api_router.get("/crypto/stakeholders/{symbol}")
async def crypto_stakeholders(symbol: str):
    sym = symbol.upper()
    if sym in CRYPTO_STAKEHOLDERS:
        base = CRYPTO_STAKEHOLDERS[sym]
        # merge with extended info if present
        if sym in CRYPTO_EXTENDED:
            return {**CRYPTO_EXTENDED[sym], **base, **{
                "whitepaper": CRYPTO_EXTENDED[sym].get("whitepaper"),
                "website": CRYPTO_EXTENDED[sym].get("website"),
                "founders": CRYPTO_EXTENDED[sym].get("founders", []),
                "consensus": CRYPTO_EXTENDED[sym].get("consensus"),
                "launch_date": CRYPTO_EXTENDED[sym].get("launch_date"),
                "tagline": CRYPTO_EXTENDED[sym].get("tagline"),
                "vc_investors": CRYPTO_EXTENDED[sym].get("vc_investors", []),
                "key_developers": CRYPTO_EXTENDED[sym].get("key_developers", []),
            }}
        return base
    if sym in CRYPTO_EXTENDED:
        return CRYPTO_EXTENDED[sym]
    raise HTTPException(status_code=404, detail="Asset not found")

@api_router.get("/crypto/stakeholders")
async def crypto_stakeholders_all():
    out = []
    seen = set()
    for k, v in CRYPTO_STAKEHOLDERS.items():
        merged = {**v}
        if k in CRYPTO_EXTENDED:
            merged.update({
                "whitepaper": CRYPTO_EXTENDED[k].get("whitepaper"),
                "website": CRYPTO_EXTENDED[k].get("website"),
                "founders": CRYPTO_EXTENDED[k].get("founders", []),
                "vc_investors": CRYPTO_EXTENDED[k].get("vc_investors", []),
            })
        out.append(merged)
        seen.add(k)
    for k, v in CRYPTO_EXTENDED.items():
        if k not in seen:
            out.append({**v, "holders": []})
    return out

# ---------- Watchlist (auth) ----------
@api_router.get("/watchlist")
async def get_watchlist(request: Request):
    user = await get_current_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    items = await db.watchlists.find({"user_id": user.user_id}, {"_id": 0}).to_list(200)
    return items

@api_router.post("/watchlist")
async def add_watchlist(item: WatchlistItem, request: Request):
    user = await get_current_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    doc = {"user_id": user.user_id, "symbol": item.symbol.upper(), "type": item.type, "added_at": datetime.now(timezone.utc).isoformat()}
    await db.watchlists.update_one(
        {"user_id": user.user_id, "symbol": doc["symbol"]},
        {"$set": doc}, upsert=True
    )
    return {"ok": True}

@api_router.delete("/watchlist/{symbol}")
async def remove_watchlist(symbol: str, request: Request):
    user = await get_current_user(request)
    if not user:
        raise HTTPException(status_code=401, detail="Not authenticated")
    await db.watchlists.delete_one({"user_id": user.user_id, "symbol": symbol.upper()})
    return {"ok": True}

# ---------- Chart historical OHLC (Yahoo Finance + Bybit Klines) ----------

# Map internal/display symbol → Yahoo ticker for stocks/indices/fx/commodities
def _resolve_yahoo(symbol: str) -> Optional[str]:
    s = symbol.upper().strip()
    # Direct stock?
    if s in STOCK_YH:
        return STOCK_YH[s]
    # Index by code (e.g., SPX, NDX, JKSE)
    for code, yh, _name, _region in INDICES_YH:
        if code == s:
            return yh
    # FX pair (EURUSD or EUR/USD)
    s_norm = s.replace("/", "")
    for pair, yh in FX_YH:
        if pair.replace("/", "").upper() == s_norm or pair.upper() == s:
            return yh
    # Commodities
    for name, code, yh in COMMODITIES_YH:
        if code == s or name.upper() == s:
            return yh
    # As-is fallback (e.g., user passes a raw Yahoo ticker like "AAPL" or "BBCA.JK")
    return s


# Bybit public kline endpoint for crypto OHLC
_BYBIT_KLINE_CACHE = {}  # (symbol, interval) -> (ts, data)
_BYBIT_KLINE_TTL = 30

def _bybit_klines(symbol: str, interval: str = "60", limit: int = 500):
    """Fetch Bybit V5 spot kline. interval in minutes: 1,3,5,15,30,60,120,240,360,720,D,W,M."""
    import time as _t
    key = (symbol.upper(), interval)
    now = _t.time()
    cached = _BYBIT_KLINE_CACHE.get(key)
    if cached and (now - cached[0]) < _BYBIT_KLINE_TTL:
        return cached[1]
    try:
        r = requests.get(
            "https://api.bybit.com/v5/market/kline",
            params={"category": "spot", "symbol": symbol.upper(), "interval": interval, "limit": min(limit, 1000)},
            timeout=8,
        )
        if r.status_code != 200:
            return []
        j = r.json()
        rows = (j.get("result", {}) or {}).get("list", []) or []
        # Bybit returns newest first: [start, open, high, low, close, volume, turnover]
        out = []
        for row in reversed(rows):
            try:
                ts_ms = int(row[0])
                out.append({
                    "time": ts_ms // 1000,
                    "open": float(row[1]),
                    "high": float(row[2]),
                    "low": float(row[3]),
                    "close": float(row[4]),
                    "volume": float(row[5]),
                })
            except Exception:
                continue
        if out:
            _BYBIT_KLINE_CACHE[key] = (now, out)
        return out
    except Exception:
        return []


# Interval/range mapping for Yahoo
_YH_INTERVAL_MAP = {
    "1m": ("1m", "1d"),    "5m": ("5m", "5d"),    "15m": ("15m", "5d"),
    "30m": ("30m", "1mo"),  "1h": ("60m", "1mo"),  "4h": ("60m", "3mo"),
    "1D": ("1d", "1y"),    "1W": ("1wk", "5y"),   "1M": ("1mo", "10y"),
}

# Interval mapping for Bybit (minutes-based + day/week/month codes)
_BYBIT_INTERVAL_MAP = {
    "1m": "1", "5m": "5", "15m": "15", "30m": "30",
    "1h": "60", "4h": "240", "1D": "D", "1W": "W", "1M": "M",
}


@api_router.get("/chart/history")
async def chart_history(symbol: str, interval: str = "1D", asset_type: str = "auto"):
    """Return OHLC history for charts.

    asset_type: "auto" | "stock" | "index" | "fx" | "commodity" | "crypto"
    interval: 1m, 5m, 15m, 30m, 1h, 4h, 1D, 1W, 1M
    """
    s = symbol.upper().strip()
    # Crypto detection
    is_crypto = (asset_type == "crypto") or (asset_type == "auto" and s.endswith("USDT"))
    if is_crypto:
        # 1) Try Bybit REST (may be geo-blocked from our pod → returns empty)
        bv = _BYBIT_INTERVAL_MAP.get(interval, "60")
        data = _bybit_klines(s, bv, 500)
        if data:
            return {"symbol": s, "interval": interval, "source": "bybit", "candles": data}
        # 2) Fallback to Yahoo crypto (BTC-USD, ETH-USD, ...) when Bybit is blocked
        base = s
        if base.endswith("USDT"):
            base = base[:-4]
        elif base.endswith("USD"):
            base = base[:-3]
        yh_crypto = f"{base}-USD"
        yh_int, yh_range = _YH_INTERVAL_MAP.get(interval, ("1d", "1y"))
        data = get_history(yh_crypto, yh_int, yh_range)
        return {"symbol": s, "interval": interval, "source": "yahoo", "candles": data}
    # else Yahoo for stocks/indices/fx/commodities
    yh = _resolve_yahoo(s)
    if not yh:
        return {"symbol": s, "interval": interval, "source": "yahoo", "candles": []}
    yh_int, yh_range = _YH_INTERVAL_MAP.get(interval, ("1d", "1y"))
    data = get_history(yh, yh_int, yh_range)
    return {"symbol": s, "interval": interval, "source": "yahoo", "candles": data}


# ---------- Crypto realtime snapshot (Binance WS aggregate) ----------
@api_router.get("/crypto/realtime")
async def crypto_realtime():
    """Latest ticks for all subscribed crypto pairs from Binance WS."""
    return crypto_stream.snapshot()

# ---------- WebSocket: crypto realtime ticks ----------
@app.websocket("/api/ws/crypto")
async def ws_crypto(websocket: WebSocket):
    await websocket.accept()
    q = crypto_stream.subscribe()
    try:
        # send initial snapshot
        await websocket.send_json({"type": "snapshot", "data": crypto_stream.snapshot()})
        while True:
            tick = await q.get()
            await websocket.send_json({"type": "tick", "data": tick})
    except WebSocketDisconnect:
        pass
    except Exception:
        pass
    finally:
        crypto_stream.unsubscribe(q)

# ---------- App wiring ----------
app.include_router(api_router)

app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origin_regex=".*",
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

@app.on_event("startup")
async def _startup():
    crypto_stream.start()
    logger.info("Crypto WS stream started")

@app.on_event("shutdown")
async def shutdown_db_client():
    crypto_stream.stop()
    client.close()
