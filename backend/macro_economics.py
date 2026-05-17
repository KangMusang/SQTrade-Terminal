"""Macro & Economics static data — central banks, sovereign yield curves, GDP, inflation.

These are curated reference data (not realtime) but US bond yields are overlaid live
from `macro_panels.live_bonds()`. CB calendar / GDP / Inflation are intentionally
curated to a recent-quarter snapshot.
"""

# Central bank rates & next-meeting tracker
CENTRAL_BANKS = [
    {"cb": "Federal Reserve",       "country": "US",  "currency": "USD", "rate": 4.50, "prev": 4.75, "next_meeting": "2026-03-19", "stance": "Hold", "bias": "neutral"},
    {"cb": "ECB",                   "country": "EU",  "currency": "EUR", "rate": 2.75, "prev": 3.00, "next_meeting": "2026-03-06", "stance": "Cut",  "bias": "dovish"},
    {"cb": "Bank of England",       "country": "UK",  "currency": "GBP", "rate": 4.50, "prev": 4.75, "next_meeting": "2026-03-20", "stance": "Cut",  "bias": "dovish"},
    {"cb": "Bank of Japan",         "country": "JP",  "currency": "JPY", "rate": 0.50, "prev": 0.25, "next_meeting": "2026-03-19", "stance": "Hike", "bias": "hawkish"},
    {"cb": "Swiss National Bank",   "country": "CH",  "currency": "CHF", "rate": 0.25, "prev": 0.50, "next_meeting": "2026-03-20", "stance": "Cut",  "bias": "dovish"},
    {"cb": "Bank of Canada",        "country": "CA",  "currency": "CAD", "rate": 3.00, "prev": 3.25, "next_meeting": "2026-03-12", "stance": "Cut",  "bias": "dovish"},
    {"cb": "Reserve Bank of Australia","country":"AU","currency": "AUD", "rate": 4.10, "prev": 4.35, "next_meeting": "2026-04-01", "stance": "Cut",  "bias": "dovish"},
    {"cb": "PBoC",                  "country": "CN",  "currency": "CNY", "rate": 3.10, "prev": 3.10, "next_meeting": "2026-03-20", "stance": "Hold", "bias": "neutral"},
    {"cb": "Bank Indonesia",        "country": "ID",  "currency": "IDR", "rate": 5.75, "prev": 6.00, "next_meeting": "2026-03-19", "stance": "Cut",  "bias": "dovish"},
    {"cb": "RBI",                   "country": "IN",  "currency": "INR", "rate": 6.25, "prev": 6.50, "next_meeting": "2026-04-09", "stance": "Cut",  "bias": "dovish"},
    {"cb": "Banco do Brasil (BCB)", "country": "BR",  "currency": "BRL", "rate":13.25, "prev":12.25, "next_meeting": "2026-03-19", "stance": "Hike", "bias": "hawkish"},
    {"cb": "CBRT",                  "country": "TR",  "currency": "TRY", "rate":45.00, "prev":47.50, "next_meeting": "2026-03-06", "stance": "Cut",  "bias": "dovish"},
]


# Curve points used by the yield-curve viewer. We attach US live yields when available.
# Yield curve maturities (years)
US_CURVE_TENORS = [
    {"label": "1M", "years": 0.083, "yield": 4.32},
    {"label": "3M", "years": 0.25,  "yield": 4.28},
    {"label": "6M", "years": 0.5,   "yield": 4.18},
    {"label": "1Y", "years": 1.0,   "yield": 4.05},
    {"label": "2Y", "years": 2.0,   "yield": 4.15},
    {"label": "5Y", "years": 5.0,   "yield": 4.35},
    {"label": "10Y","years": 10.0,  "yield": 4.55},
    {"label": "20Y","years": 20.0,  "yield": 4.78},
    {"label": "30Y","years": 30.0,  "yield": 4.72},
]

# Sovereign 10Y yields snapshot (for cross-country comparison)
SOVEREIGN_10Y = [
    {"country": "US",  "yield": 4.55, "change_bp":  -2.1},
    {"country": "DE",  "yield": 2.45, "change_bp":  -1.4},
    {"country": "UK",  "yield": 4.62, "change_bp":   0.8},
    {"country": "FR",  "yield": 3.18, "change_bp":  -1.0},
    {"country": "IT",  "yield": 3.74, "change_bp":   0.4},
    {"country": "ES",  "yield": 3.12, "change_bp":  -0.6},
    {"country": "JP",  "yield": 1.35, "change_bp":   1.6},
    {"country": "CN",  "yield": 1.72, "change_bp":  -0.2},
    {"country": "IN",  "yield": 6.78, "change_bp":  -0.9},
    {"country": "BR",  "yield":13.62, "change_bp":   3.4},
    {"country": "ID",  "yield": 6.85, "change_bp":  -1.2},
    {"country": "AU",  "yield": 4.32, "change_bp":  -1.7},
    {"country": "CA",  "yield": 3.05, "change_bp":  -0.5},
]

# GDP, inflation & unemployment by country (latest available quarter / month)
COUNTRY_MACRO = [
    {"country": "United States", "iso": "USA", "iso2": "US", "gdp_usd_b":28780, "gdp_yoy": 2.8, "cpi_yoy": 2.9, "unemp": 4.1, "policy_rate": 4.50},
    {"country": "China",         "iso": "CHN", "iso2": "CN", "gdp_usd_b":18540, "gdp_yoy": 5.2, "cpi_yoy": 0.4, "unemp": 5.0, "policy_rate": 3.10},
    {"country": "Germany",       "iso": "DEU", "iso2": "DE", "gdp_usd_b": 4528, "gdp_yoy":-0.3, "cpi_yoy": 2.3, "unemp": 5.9, "policy_rate": 2.75},
    {"country": "Japan",         "iso": "JPN", "iso2": "JP", "gdp_usd_b": 4108, "gdp_yoy": 1.2, "cpi_yoy": 2.7, "unemp": 2.5, "policy_rate": 0.50},
    {"country": "India",         "iso": "IND", "iso2": "IN", "gdp_usd_b": 3935, "gdp_yoy": 6.8, "cpi_yoy": 4.5, "unemp": 7.2, "policy_rate": 6.25},
    {"country": "United Kingdom","iso": "GBR", "iso2": "UK", "gdp_usd_b": 3495, "gdp_yoy": 0.9, "cpi_yoy": 2.6, "unemp": 4.4, "policy_rate": 4.50},
    {"country": "France",        "iso": "FRA", "iso2": "FR", "gdp_usd_b": 3175, "gdp_yoy": 0.8, "cpi_yoy": 1.9, "unemp": 7.3, "policy_rate": 2.75},
    {"country": "Italy",         "iso": "ITA", "iso2": "IT", "gdp_usd_b": 2376, "gdp_yoy": 0.6, "cpi_yoy": 1.7, "unemp": 6.2, "policy_rate": 2.75},
    {"country": "Brazil",        "iso": "BRA", "iso2": "BR", "gdp_usd_b": 2188, "gdp_yoy": 3.1, "cpi_yoy": 4.8, "unemp": 6.1, "policy_rate":13.25},
    {"country": "Canada",        "iso": "CAN", "iso2": "CA", "gdp_usd_b": 2240, "gdp_yoy": 1.5, "cpi_yoy": 2.1, "unemp": 6.6, "policy_rate": 3.00},
    {"country": "Russia",        "iso": "RUS", "iso2": "RU", "gdp_usd_b": 2240, "gdp_yoy": 3.6, "cpi_yoy": 8.4, "unemp": 2.3, "policy_rate":21.00},
    {"country": "Korea",         "iso": "KOR", "iso2": "KR", "gdp_usd_b": 1870, "gdp_yoy": 2.1, "cpi_yoy": 1.9, "unemp": 2.7, "policy_rate": 3.00},
    {"country": "Australia",     "iso": "AUS", "iso2": "AU", "gdp_usd_b": 1750, "gdp_yoy": 1.1, "cpi_yoy": 2.8, "unemp": 4.2, "policy_rate": 4.10},
    {"country": "Mexico",        "iso": "MEX", "iso2": "MX", "gdp_usd_b": 1840, "gdp_yoy": 1.6, "cpi_yoy": 4.3, "unemp": 2.9, "policy_rate":10.25},
    {"country": "Spain",         "iso": "ESP", "iso2": "ES", "gdp_usd_b": 1620, "gdp_yoy": 2.6, "cpi_yoy": 2.0, "unemp":11.2, "policy_rate": 2.75},
    {"country": "Indonesia",     "iso": "IDN", "iso2": "ID", "gdp_usd_b": 1430, "gdp_yoy": 5.0, "cpi_yoy": 1.7, "unemp": 4.9, "policy_rate": 5.75},
    {"country": "Saudi Arabia",  "iso": "SAU", "iso2": "SA", "gdp_usd_b": 1110, "gdp_yoy": 1.8, "cpi_yoy": 1.7, "unemp": 4.4, "policy_rate": 5.00},
    {"country": "Netherlands",   "iso": "NLD", "iso2": "NL", "gdp_usd_b": 1118, "gdp_yoy": 1.0, "cpi_yoy": 2.1, "unemp": 3.6, "policy_rate": 2.75},
    {"country": "Switzerland",   "iso": "CHE", "iso2": "CH", "gdp_usd_b":  920, "gdp_yoy": 1.3, "cpi_yoy": 0.6, "unemp": 2.4, "policy_rate": 0.25},
    {"country": "Türkiye",       "iso": "TUR", "iso2": "TR", "gdp_usd_b": 1108, "gdp_yoy": 3.0, "cpi_yoy":42.1, "unemp": 8.7, "policy_rate":45.00},
    {"country": "South Africa",  "iso": "ZAF", "iso2": "ZA", "gdp_usd_b":  380, "gdp_yoy": 1.4, "cpi_yoy": 3.0, "unemp":33.5, "policy_rate": 7.50},
    {"country": "Argentina",     "iso": "ARG", "iso2": "AR", "gdp_usd_b":  640, "gdp_yoy":-2.8, "cpi_yoy":117.8, "unemp": 7.6, "policy_rate":29.00},
    {"country": "Singapore",     "iso": "SGP", "iso2": "SG", "gdp_usd_b":  525, "gdp_yoy": 4.0, "cpi_yoy": 1.6, "unemp": 1.9, "policy_rate": 3.00},
    {"country": "Thailand",      "iso": "THA", "iso2": "TH", "gdp_usd_b":  515, "gdp_yoy": 2.7, "cpi_yoy": 1.0, "unemp": 1.1, "policy_rate": 2.25},
    {"country": "Malaysia",      "iso": "MYS", "iso2": "MY", "gdp_usd_b":  445, "gdp_yoy": 5.1, "cpi_yoy": 1.8, "unemp": 3.1, "policy_rate": 3.00},
    {"country": "Philippines",   "iso": "PHL", "iso2": "PH", "gdp_usd_b":  470, "gdp_yoy": 5.9, "cpi_yoy": 2.9, "unemp": 4.3, "policy_rate": 5.75},
    {"country": "Vietnam",       "iso": "VNM", "iso2": "VN", "gdp_usd_b":  470, "gdp_yoy": 6.8, "cpi_yoy": 2.9, "unemp": 2.2, "policy_rate": 4.50},
]


def get_central_banks():
    return CENTRAL_BANKS


def get_yield_curve(live_yields=None):
    """Return US yield curve. Overlay live tenors when present.
    live_yields: dict like {"2Y": 4.18, "5Y": 4.34, "10Y": 4.56, "30Y": 4.71}
    """
    curve = []
    for t in US_CURVE_TENORS:
        y = t["yield"]
        if live_yields and t["label"] in live_yields:
            y = live_yields[t["label"]]
        curve.append({**t, "yield": round(y, 3)})
    # Spread metrics
    by_label = {p["label"]: p["yield"] for p in curve}
    spread_10y2y = round((by_label.get("10Y", 0) - by_label.get("2Y", 0)) * 100, 1)
    spread_10y3m = round((by_label.get("10Y", 0) - by_label.get("3M", 0)) * 100, 1)
    return {
        "tenors": curve,
        "spread_10y2y_bp": spread_10y2y,
        "spread_10y3m_bp": spread_10y3m,
        "inverted": spread_10y2y < 0,
    }


def get_sovereign_yields():
    return SOVEREIGN_10Y


def get_country_macro():
    return COUNTRY_MACRO
