"""Bond yields, sector ETFs, market breadth — all live via Yahoo Finance HTTP."""
from live_market import get_quotes

BOND_YH = [
    ("US 2Y", "^IRX"),     # 13-week Treasury (proxy)
    ("US 10Y", "^TNX"),    # 10-year Treasury yield
    ("US 30Y", "^TYX"),    # 30-year Treasury yield
    ("US 5Y", "^FVX"),     # 5-year Treasury yield
]

# Sector ETFs (SPDR Select Sector)
SECTOR_YH = [
    ("XLK", "Technology", "XLK"),
    ("XLF", "Financials", "XLF"),
    ("XLE", "Energy", "XLE"),
    ("XLV", "Healthcare", "XLV"),
    ("XLI", "Industrials", "XLI"),
    ("XLY", "Consumer Discretionary", "XLY"),
    ("XLP", "Consumer Staples", "XLP"),
    ("XLU", "Utilities", "XLU"),
    ("XLB", "Materials", "XLB"),
    ("XLRE", "Real Estate", "XLRE"),
    ("XLC", "Communication", "XLC"),
]

VOLATILITY_YH = [
    ("VIX", "^VIX", "CBOE Volatility Index"),
    ("VVIX", "^VVIX", "VIX of VIX"),
    ("MOVE", "^MOVE", "MOVE Bond Vol"),
    ("VXN", "^VXN", "Nasdaq Volatility"),
]

# Major ETFs / index-tracking
ETF_YH = [
    ("SPY", "S&P 500 ETF", "SPY"),
    ("QQQ", "Nasdaq 100 ETF", "QQQ"),
    ("IWM", "Russell 2000 ETF", "IWM"),
    ("DIA", "Dow ETF", "DIA"),
    ("EFA", "EAFE Developed", "EFA"),
    ("EEM", "Emerging Markets", "EEM"),
    ("TLT", "20Y+ Treasury", "TLT"),
    ("HYG", "High Yield Bond", "HYG"),
    ("GLD", "Gold ETF", "GLD"),
    ("USO", "Oil ETF", "USO"),
]


def _fmt(rows, label_map=None):
    out = []
    for r in rows:
        yh = r[1] if len(r) == 2 else r[2]
        sym = r[0]
        name = r[1] if len(r) == 3 else r[0]
        out.append({"symbol": sym, "name": name, "yh": yh})
    return out


def live_bonds():
    syms = [yh for _, yh in BOND_YH]
    q = get_quotes(syms)
    out = []
    for sym, yh in BOND_YH:
        d = q.get(yh)
        if d:
            out.append({"symbol": sym, "yield": round(d["price"], 3), "change_bp": round(d["change"] * 100, 1), "change_pct": round(d["change_pct"], 2)})
    return out


def live_sectors():
    syms = [yh for _, _, yh in SECTOR_YH]
    q = get_quotes(syms)
    out = []
    for sym, name, yh in SECTOR_YH:
        d = q.get(yh)
        if d:
            out.append({"symbol": sym, "name": name, "price": round(d["price"], 2), "change": round(d["change"], 2), "change_pct": round(d["change_pct"], 2), "volume": d.get("volume", 0)})
    return out


def live_volatility():
    syms = [yh for _, yh, _ in VOLATILITY_YH]
    q = get_quotes(syms)
    out = []
    for sym, yh, name in VOLATILITY_YH:
        d = q.get(yh)
        if d:
            out.append({"symbol": sym, "name": name, "price": round(d["price"], 2), "change_pct": round(d["change_pct"], 2)})
    return out


def live_etfs():
    syms = [yh for _, _, yh in ETF_YH]
    q = get_quotes(syms)
    out = []
    for sym, name, yh in ETF_YH:
        d = q.get(yh)
        if d:
            out.append({"symbol": sym, "name": name, "price": round(d["price"], 2), "change_pct": round(d["change_pct"], 2), "volume": d.get("volume", 0)})
    return out
