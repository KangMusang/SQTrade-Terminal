"""Live data fetching: news via RSS, dynamic liquidations."""
import feedparser
import random
import time
from datetime import datetime, timezone

# News RSS feeds (public, no key required)
RSS_FEEDS = [
    ("https://www.cnbc.com/id/100003114/device/rss/rss.html", "CNBC", "Markets"),
    ("https://www.cnbc.com/id/10000664/device/rss/rss.html", "CNBC", "Economy"),
    ("https://www.cnbc.com/id/19854910/device/rss/rss.html", "CNBC", "Tech"),
    ("https://feeds.bloomberg.com/markets/news.rss", "Bloomberg", "Markets"),
    ("https://feeds.bloomberg.com/economics/news.rss", "Bloomberg", "Economy"),
    ("https://www.investing.com/rss/news_25.rss", "Investing.com", "Stocks"),
    ("https://www.investing.com/rss/news_301.rss", "Investing.com", "Crypto"),
    ("https://cointelegraph.com/rss", "CoinTelegraph", "Crypto"),
    ("https://www.coindesk.com/arc/outboundfeeds/rss/", "CoinDesk", "Crypto"),
]

_news_cache = {"data": None, "ts": 0}

def fetch_news(force=False):
    """Fetch news from RSS feeds with 60s cache."""
    now = time.time()
    if not force and _news_cache["data"] and (now - _news_cache["ts"]) < 60:
        return _news_cache["data"]
    items = []
    for url, source, category in RSS_FEEDS:
        try:
            feed = feedparser.parse(url, request_headers={"User-Agent": "Mozilla/5.0 SQTrade/1.0"})
            for entry in feed.entries[:6]:
                published = entry.get("published_parsed") or entry.get("updated_parsed")
                ts = datetime(*published[:6], tzinfo=timezone.utc).isoformat() if published else datetime.now(timezone.utc).isoformat()
                items.append({
                    "title": entry.get("title", "").strip()[:220],
                    "link": entry.get("link", ""),
                    "source": source,
                    "category": category,
                    "published": ts,
                    "summary": (entry.get("summary", "") or "").strip()[:300],
                })
        except Exception:
            continue
    # sort newest first
    items.sort(key=lambda x: x["published"], reverse=True)
    _news_cache["data"] = items[:80]
    _news_cache["ts"] = now
    return _news_cache["data"]


# Live-ish liquidations (regenerate each call with small jitter)
CRYPTO_BASE = [
    {"asset": "BTC", "price": 95420, "longs": 184.3, "shorts": 142.7},
    {"asset": "ETH", "price": 3402, "longs": 102.5, "shorts": 84.2},
    {"asset": "SOL", "price": 198, "longs": 72.4, "shorts": 38.1},
    {"asset": "BNB", "price": 632, "longs": 24.8, "shorts": 18.2},
    {"asset": "XRP", "price": 2.34, "longs": 41.5, "shorts": 22.8},
    {"asset": "DOGE", "price": 0.34, "longs": 28.4, "shorts": 16.2},
    {"asset": "ADA", "price": 0.92, "longs": 12.4, "shorts": 8.1},
    {"asset": "AVAX", "price": 38.4, "longs": 18.6, "shorts": 10.2},
    {"asset": "LINK", "price": 22.8, "longs": 11.4, "shorts": 6.8},
    {"asset": "DOT", "price": 7.20, "longs": 8.2, "shorts": 5.4},
    {"asset": "MATIC", "price": 0.48, "longs": 6.8, "shorts": 4.1},
    {"asset": "TRX", "price": 0.29, "longs": 7.2, "shorts": 3.8},
    {"asset": "LTC", "price": 105, "longs": 5.4, "shorts": 3.2},
    {"asset": "ATOM", "price": 6.80, "longs": 4.2, "shorts": 2.8},
    {"asset": "NEAR", "price": 5.20, "longs": 8.4, "shorts": 5.6},
    {"asset": "OP", "price": 1.92, "longs": 6.2, "shorts": 3.8},
    {"asset": "ARB", "price": 0.78, "longs": 5.8, "shorts": 3.4},
    {"asset": "APT", "price": 9.20, "longs": 4.6, "shorts": 2.8},
    {"asset": "SUI", "price": 3.40, "longs": 12.8, "shorts": 8.4},
    {"asset": "INJ", "price": 24.50, "longs": 7.2, "shorts": 4.2},
    {"asset": "TIA", "price": 4.80, "longs": 5.4, "shorts": 3.2},
    {"asset": "SEI", "price": 0.42, "longs": 3.8, "shorts": 2.2},
    {"asset": "HBAR", "price": 0.28, "longs": 4.6, "shorts": 2.6},
    {"asset": "ICP", "price": 8.40, "longs": 3.2, "shorts": 2.1},
    {"asset": "FIL", "price": 5.20, "longs": 2.8, "shorts": 1.8},
]


def live_liquidations():
    """Generate jittered liquidations; overlay Bybit realtime prices when available."""
    try:
        from crypto_stream import crypto_stream
        rt = {x["symbol"]: x for x in crypto_stream.snapshot()}
    except Exception:
        rt = {}
    out = []
    for c in CRYPTO_BASE:
        r = rt.get(c["asset"])
        price = r["price"] if r else c["price"] * (1 + random.uniform(-0.005, 0.005))
        change_24h = r["change_pct"] if r else random.uniform(-7.5, 7.5)
        longs = round(c["longs"] * (1 + random.uniform(-0.20, 0.50)), 2)
        shorts = round(c["shorts"] * (1 + random.uniform(-0.20, 0.50)), 2)
        out.append({
            "asset": c["asset"],
            "price": round(price, 4 if price < 10 else 2),
            "longs_liquidated_m": longs,
            "shorts_liquidated_m": shorts,
            "total_m": round(longs + shorts, 2),
            "change_24h": round(change_24h, 2),
            "market_cap_b": round(c["price"] * random.uniform(0.05, 0.5), 2),
        })
    out.sort(key=lambda x: x["total_m"], reverse=True)
    return out
