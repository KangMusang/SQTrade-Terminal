"""Mock data for SQTrade Terminal - companies, oil rigs, liquidations, news, calendar."""
from datetime import datetime, timedelta, timezone
import random

random.seed(42)

# ---------- COMPANIES ----------
COMPANIES = [
    {"symbol": "AAPL", "name": "Apple Inc.", "sector": "Technology", "industry": "Consumer Electronics", "country": "USA", "exchange": "NASDAQ", "ceo": "Tim Cook", "employees": 164000, "founded": 1976, "headquarters": "Cupertino, California", "website": "apple.com", "market_cap": 3450.2, "price": 226.34, "change": 1.42, "change_pct": 0.63, "volume": 52400000, "pe": 34.21, "eps": 6.61, "dividend_yield": 0.43, "beta": 1.24, "52w_high": 237.49, "52w_low": 164.08, "description": "Apple Inc. designs, manufactures, and markets smartphones, personal computers, tablets, wearables, and accessories worldwide."},
    {"symbol": "MSFT", "name": "Microsoft Corporation", "sector": "Technology", "industry": "Software—Infrastructure", "country": "USA", "exchange": "NASDAQ", "ceo": "Satya Nadella", "employees": 228000, "founded": 1975, "headquarters": "Redmond, Washington", "website": "microsoft.com", "market_cap": 3120.5, "price": 419.83, "change": -2.14, "change_pct": -0.51, "volume": 21300000, "pe": 36.45, "eps": 11.52, "dividend_yield": 0.71, "beta": 0.91, "52w_high": 468.35, "52w_low": 309.45, "description": "Microsoft develops, licenses, and supports software, services, devices, and solutions worldwide."},
    {"symbol": "GOOGL", "name": "Alphabet Inc.", "sector": "Communication Services", "industry": "Internet Content", "country": "USA", "exchange": "NASDAQ", "ceo": "Sundar Pichai", "employees": 182502, "founded": 1998, "headquarters": "Mountain View, California", "website": "abc.xyz", "market_cap": 2180.6, "price": 175.28, "change": 0.94, "change_pct": 0.54, "volume": 18900000, "pe": 26.18, "eps": 6.70, "dividend_yield": 0.45, "beta": 1.04, "52w_high": 191.75, "52w_low": 130.66, "description": "Alphabet provides various products and platforms in the United States, Europe, the Middle East, Africa, the Asia-Pacific, Canada, and Latin America."},
    {"symbol": "AMZN", "name": "Amazon.com Inc.", "sector": "Consumer Cyclical", "industry": "Internet Retail", "country": "USA", "exchange": "NASDAQ", "ceo": "Andy Jassy", "employees": 1525000, "founded": 1994, "headquarters": "Seattle, Washington", "website": "amazon.com", "market_cap": 1980.4, "price": 188.91, "change": 3.21, "change_pct": 1.73, "volume": 34200000, "pe": 47.20, "eps": 4.00, "dividend_yield": 0.0, "beta": 1.20, "52w_high": 201.20, "52w_low": 118.35, "description": "Amazon.com engages in retail sale of consumer products and subscriptions through online and physical stores."},
    {"symbol": "NVDA", "name": "NVIDIA Corporation", "sector": "Technology", "industry": "Semiconductors", "country": "USA", "exchange": "NASDAQ", "ceo": "Jensen Huang", "employees": 29600, "founded": 1993, "headquarters": "Santa Clara, California", "website": "nvidia.com", "market_cap": 2960.8, "price": 121.45, "change": 4.89, "change_pct": 4.19, "volume": 412300000, "pe": 64.30, "eps": 1.89, "dividend_yield": 0.03, "beta": 1.68, "52w_high": 140.76, "52w_low": 39.23, "description": "NVIDIA Corporation provides graphics, computing and networking solutions worldwide."},
    {"symbol": "META", "name": "Meta Platforms Inc.", "sector": "Communication Services", "industry": "Internet Content", "country": "USA", "exchange": "NASDAQ", "ceo": "Mark Zuckerberg", "employees": 70799, "founded": 2004, "headquarters": "Menlo Park, California", "website": "meta.com", "market_cap": 1320.7, "price": 520.45, "change": -1.83, "change_pct": -0.35, "volume": 14200000, "pe": 28.50, "eps": 18.26, "dividend_yield": 0.39, "beta": 1.22, "52w_high": 544.23, "52w_low": 286.79, "description": "Meta Platforms develops products that enable people to connect through mobile devices, computers, and other devices."},
    {"symbol": "TSLA", "name": "Tesla Inc.", "sector": "Consumer Cyclical", "industry": "Auto Manufacturers", "country": "USA", "exchange": "NASDAQ", "ceo": "Elon Musk", "employees": 140473, "founded": 2003, "headquarters": "Austin, Texas", "website": "tesla.com", "market_cap": 720.3, "price": 226.17, "change": -5.42, "change_pct": -2.34, "volume": 89200000, "pe": 64.91, "eps": 3.48, "dividend_yield": 0.0, "beta": 2.31, "52w_high": 299.29, "52w_low": 138.80, "description": "Tesla designs, develops, manufactures, leases, and sells electric vehicles and energy generation/storage systems."},
    {"symbol": "BRK.B", "name": "Berkshire Hathaway Inc.", "sector": "Financial Services", "industry": "Insurance—Diversified", "country": "USA", "exchange": "NYSE", "ceo": "Warren Buffett", "employees": 396500, "founded": 1839, "headquarters": "Omaha, Nebraska", "website": "berkshirehathaway.com", "market_cap": 925.4, "price": 432.18, "change": 0.71, "change_pct": 0.16, "volume": 3100000, "pe": 12.30, "eps": 35.13, "dividend_yield": 0.0, "beta": 0.87, "52w_high": 442.69, "52w_low": 351.81, "description": "Berkshire Hathaway, through its subsidiaries, engages in the insurance, freight rail transportation, and utility businesses."},
    {"symbol": "JPM", "name": "JPMorgan Chase & Co.", "sector": "Financial Services", "industry": "Banks—Diversified", "country": "USA", "exchange": "NYSE", "ceo": "Jamie Dimon", "employees": 309926, "founded": 1799, "headquarters": "New York, New York", "website": "jpmorganchase.com", "market_cap": 612.8, "price": 215.34, "change": 1.12, "change_pct": 0.52, "volume": 7800000, "pe": 12.10, "eps": 17.79, "dividend_yield": 2.18, "beta": 1.10, "52w_high": 218.46, "52w_low": 135.19, "description": "JPMorgan Chase operates as a financial services company worldwide."},
    {"symbol": "V", "name": "Visa Inc.", "sector": "Financial Services", "industry": "Credit Services", "country": "USA", "exchange": "NYSE", "ceo": "Ryan McInerney", "employees": 28800, "founded": 1958, "headquarters": "San Francisco, California", "website": "visa.com", "market_cap": 510.6, "price": 268.91, "change": 2.34, "change_pct": 0.88, "volume": 5100000, "pe": 30.45, "eps": 8.83, "dividend_yield": 0.78, "beta": 0.94, "52w_high": 290.96, "52w_low": 227.77, "description": "Visa operates as a payments technology company worldwide."},
    {"symbol": "XOM", "name": "Exxon Mobil Corporation", "sector": "Energy", "industry": "Oil & Gas Integrated", "country": "USA", "exchange": "NYSE", "ceo": "Darren Woods", "employees": 62000, "founded": 1999, "headquarters": "Spring, Texas", "function": "Integrated oil major", "website": "exxonmobil.com", "market_cap": 510.1, "price": 116.42, "change": -0.84, "change_pct": -0.72, "volume": 13900000, "pe": 13.91, "eps": 8.37, "dividend_yield": 3.27, "beta": 0.93, "52w_high": 126.34, "52w_low": 95.77, "description": "Exxon Mobil explores for and produces crude oil and natural gas in the United States and internationally."},
    {"symbol": "WMT", "name": "Walmart Inc.", "sector": "Consumer Defensive", "industry": "Discount Stores", "country": "USA", "exchange": "NYSE", "ceo": "Doug McMillon", "employees": 2100000, "founded": 1962, "headquarters": "Bentonville, Arkansas", "website": "walmart.com", "market_cap": 580.2, "price": 72.18, "change": 0.31, "change_pct": 0.43, "volume": 13400000, "pe": 30.10, "eps": 2.40, "dividend_yield": 1.15, "beta": 0.51, "52w_high": 75.19, "52w_low": 49.85, "description": "Walmart engages in the operation of retail, wholesale, and other units worldwide."},
    {"symbol": "JNJ", "name": "Johnson & Johnson", "sector": "Healthcare", "industry": "Drug Manufacturers", "country": "USA", "exchange": "NYSE", "ceo": "Joaquin Duato", "employees": 131900, "founded": 1886, "headquarters": "New Brunswick, New Jersey", "website": "jnj.com", "market_cap": 380.3, "price": 158.62, "change": -0.42, "change_pct": -0.26, "volume": 6800000, "pe": 23.10, "eps": 6.87, "dividend_yield": 3.13, "beta": 0.52, "52w_high": 168.85, "52w_low": 143.13, "description": "Johnson & Johnson researches and develops, manufactures, and sells various products in the healthcare field."},
    {"symbol": "PG", "name": "Procter & Gamble Co.", "sector": "Consumer Defensive", "industry": "Household Products", "country": "USA", "exchange": "NYSE", "ceo": "Jon Moeller", "employees": 107000, "founded": 1837, "headquarters": "Cincinnati, Ohio", "website": "pg.com", "market_cap": 395.1, "price": 167.84, "change": 0.93, "change_pct": 0.56, "volume": 5200000, "pe": 28.40, "eps": 5.91, "dividend_yield": 2.42, "beta": 0.43, "52w_high": 171.69, "52w_low": 141.45, "description": "Procter & Gamble provides branded consumer packaged goods worldwide."},
    {"symbol": "MA", "name": "Mastercard Inc.", "sector": "Financial Services", "industry": "Credit Services", "country": "USA", "exchange": "NYSE", "ceo": "Michael Miebach", "employees": 33400, "founded": 1966, "headquarters": "Purchase, New York", "website": "mastercard.com", "market_cap": 460.2, "price": 487.34, "change": 3.21, "change_pct": 0.66, "volume": 2400000, "pe": 36.70, "eps": 13.28, "dividend_yield": 0.55, "beta": 1.05, "52w_high": 498.85, "52w_low": 393.13, "description": "Mastercard provides transaction processing and other payment-related products and services."},
    {"symbol": "UNH", "name": "UnitedHealth Group Inc.", "sector": "Healthcare", "industry": "Healthcare Plans", "country": "USA", "exchange": "NYSE", "ceo": "Andrew Witty", "employees": 440000, "founded": 1977, "headquarters": "Minnetonka, Minnesota", "website": "unitedhealthgroup.com", "market_cap": 510.4, "price": 552.87, "change": -2.43, "change_pct": -0.44, "volume": 3100000, "pe": 32.30, "eps": 17.12, "dividend_yield": 1.52, "beta": 0.55, "52w_high": 630.73, "52w_low": 436.34, "description": "UnitedHealth Group operates as a diversified health care company in the United States."},
    {"symbol": "ORCL", "name": "Oracle Corporation", "sector": "Technology", "industry": "Software—Infrastructure", "country": "USA", "exchange": "NYSE", "ceo": "Safra Catz", "employees": 159000, "founded": 1977, "headquarters": "Austin, Texas", "website": "oracle.com", "market_cap": 410.2, "price": 148.92, "change": 1.83, "change_pct": 1.24, "volume": 8400000, "pe": 38.10, "eps": 3.91, "dividend_yield": 1.07, "beta": 0.99, "52w_high": 151.39, "52w_low": 99.26, "description": "Oracle offers products and services that address enterprise IT environments worldwide."},
    {"symbol": "HD", "name": "The Home Depot Inc.", "sector": "Consumer Cyclical", "industry": "Home Improvement Retail", "country": "USA", "exchange": "NYSE", "ceo": "Edward Decker", "employees": 470100, "founded": 1978, "headquarters": "Atlanta, Georgia", "website": "homedepot.com", "market_cap": 380.8, "price": 384.21, "change": -1.21, "change_pct": -0.31, "volume": 3200000, "pe": 25.50, "eps": 15.07, "dividend_yield": 2.34, "beta": 0.99, "52w_high": 416.55, "52w_low": 274.26, "description": "The Home Depot operates as a home improvement retailer."},
    {"symbol": "CVX", "name": "Chevron Corporation", "sector": "Energy", "industry": "Oil & Gas Integrated", "country": "USA", "exchange": "NYSE", "ceo": "Mike Wirth", "employees": 45600, "founded": 1879, "headquarters": "San Ramon, California", "website": "chevron.com", "market_cap": 280.6, "price": 152.34, "change": -0.83, "change_pct": -0.54, "volume": 8100000, "pe": 14.50, "eps": 10.50, "dividend_yield": 4.28, "beta": 1.14, "52w_high": 167.11, "52w_low": 135.37, "description": "Chevron engages in integrated energy and chemicals operations worldwide."},
    {"symbol": "TSM", "name": "Taiwan Semiconductor Mfg.", "sector": "Technology", "industry": "Semiconductors", "country": "Taiwan", "exchange": "NYSE", "ceo": "C.C. Wei", "employees": 76478, "founded": 1987, "headquarters": "Hsinchu, Taiwan", "website": "tsmc.com", "market_cap": 920.5, "price": 178.83, "change": 2.91, "change_pct": 1.65, "volume": 9200000, "pe": 30.20, "eps": 5.92, "dividend_yield": 1.07, "beta": 1.21, "52w_high": 193.47, "52w_low": 84.02, "description": "Taiwan Semiconductor Manufacturing manufactures and sells integrated circuits and semiconductors."},
]

# Add financials to each company
def build_financials(market_cap_b):
    rev = market_cap_b * 0.35
    return {
        "income_statement": [
            {"period": "2024", "revenue": round(rev, 2), "gross_profit": round(rev * 0.42, 2), "operating_income": round(rev * 0.28, 2), "net_income": round(rev * 0.22, 2), "eps": round(market_cap_b * 0.0019, 2)},
            {"period": "2023", "revenue": round(rev * 0.92, 2), "gross_profit": round(rev * 0.92 * 0.40, 2), "operating_income": round(rev * 0.92 * 0.26, 2), "net_income": round(rev * 0.92 * 0.20, 2), "eps": round(market_cap_b * 0.0017, 2)},
            {"period": "2022", "revenue": round(rev * 0.85, 2), "gross_profit": round(rev * 0.85 * 0.39, 2), "operating_income": round(rev * 0.85 * 0.24, 2), "net_income": round(rev * 0.85 * 0.18, 2), "eps": round(market_cap_b * 0.0015, 2)},
        ],
        "balance_sheet": [
            {"period": "2024", "total_assets": round(market_cap_b * 0.85, 2), "total_liabilities": round(market_cap_b * 0.48, 2), "total_equity": round(market_cap_b * 0.37, 2), "cash": round(market_cap_b * 0.12, 2), "debt": round(market_cap_b * 0.22, 2)},
            {"period": "2023", "total_assets": round(market_cap_b * 0.78, 2), "total_liabilities": round(market_cap_b * 0.45, 2), "total_equity": round(market_cap_b * 0.33, 2), "cash": round(market_cap_b * 0.11, 2), "debt": round(market_cap_b * 0.20, 2)},
            {"period": "2022", "total_assets": round(market_cap_b * 0.72, 2), "total_liabilities": round(market_cap_b * 0.42, 2), "total_equity": round(market_cap_b * 0.30, 2), "cash": round(market_cap_b * 0.10, 2), "debt": round(market_cap_b * 0.18, 2)},
        ],
        "cash_flow": [
            {"period": "2024", "operating_cf": round(rev * 0.30, 2), "investing_cf": round(-rev * 0.10, 2), "financing_cf": round(-rev * 0.15, 2), "free_cf": round(rev * 0.22, 2)},
            {"period": "2023", "operating_cf": round(rev * 0.27, 2), "investing_cf": round(-rev * 0.09, 2), "financing_cf": round(-rev * 0.13, 2), "free_cf": round(rev * 0.19, 2)},
            {"period": "2022", "operating_cf": round(rev * 0.24, 2), "investing_cf": round(-rev * 0.08, 2), "financing_cf": round(-rev * 0.12, 2), "free_cf": round(rev * 0.17, 2)},
        ],
    }

STAKEHOLDERS_TEMPLATE = [
    {"name": "Vanguard Group", "type": "Institutional", "shares_pct": 8.7, "value_b": 0, "shares_m": 0},
    {"name": "BlackRock Inc.", "type": "Institutional", "shares_pct": 7.2, "value_b": 0, "shares_m": 0},
    {"name": "State Street Corp.", "type": "Institutional", "shares_pct": 4.1, "value_b": 0, "shares_m": 0},
    {"name": "Berkshire Hathaway", "type": "Institutional", "shares_pct": 2.8, "value_b": 0, "shares_m": 0},
    {"name": "FMR LLC (Fidelity)", "type": "Institutional", "shares_pct": 2.3, "value_b": 0, "shares_m": 0},
    {"name": "Geode Capital Mgmt", "type": "Institutional", "shares_pct": 1.9, "value_b": 0, "shares_m": 0},
    {"name": "T. Rowe Price", "type": "Institutional", "shares_pct": 1.5, "value_b": 0, "shares_m": 0},
    {"name": "Insiders", "type": "Insider", "shares_pct": 0.6, "value_b": 0, "shares_m": 0},
]

for c in COMPANIES:
    c["financials"] = build_financials(c["market_cap"])
    c["stakeholders"] = [
        {**s, "value_b": round(c["market_cap"] * s["shares_pct"] / 100, 2), "shares_m": round(c["market_cap"] * 1000 * s["shares_pct"] / 100 / c["price"], 2)}
        for s in STAKEHOLDERS_TEMPLATE
    ]

# Inject currency, index_name, and FY2025 actuals + FY2026E projections onto all companies.
# Currency by exchange — falls back to USD.
_EXCHANGE_CCY = {
    "NASDAQ": "USD", "NYSE": "USD", "AMEX": "USD", "OTC": "USD",
    "IDX": "IDR", "LSE": "GBP", "HKEX": "HKD", "TSE": "JPY",
    "SIX": "CHF", "EPA": "EUR", "XETRA": "EUR", "KRX": "KRW",
    "SSE": "CNY", "SZSE": "CNY", "BVSP": "BRL", "ASX": "AUD",
}
_EXCHANGE_INDEX = {
    "NASDAQ": "NDX", "NYSE": "DJI", "AMEX": "SPX",
    "IDX": "JKSE", "LSE": "FTSE", "HKEX": "HSI",
    "TSE": "N225", "SIX": "SMI", "EPA": "CAC",
    "XETRA": "DAX", "KRX": "KOSPI", "SSE": "SSEC",
    "SZSE": "SZ", "BVSP": "BVSP", "ASX": "ASX", "OTC": "—",
}

def _enrich_company(c):
    ex = c.get("exchange", "NYSE").upper()
    c.setdefault("currency", _EXCHANGE_CCY.get(ex, "USD"))
    c.setdefault("index_name", _EXCHANGE_INDEX.get(ex, "—"))
    # Add FY2025 + FY2026E (estimate) to financials if not already present
    fin = c.get("financials", {})
    inc = fin.get("income_statement", [])
    bal = fin.get("balance_sheet", [])
    cf = fin.get("cash_flow", [])
    has_2025 = any(r.get("period", "").startswith("2025") for r in inc)
    has_2026 = any(r.get("period", "").startswith("2026") for r in inc)
    if inc and not has_2025:
        base = inc[0]  # latest FY2024 entry
        inc.insert(0, {
            "period": "2025A",
            "revenue": round(base["revenue"] * 1.09, 2),
            "gross_profit": round(base["gross_profit"] * 1.10, 2),
            "operating_income": round(base["operating_income"] * 1.12, 2),
            "net_income": round(base["net_income"] * 1.13, 2),
            "eps": round(base["eps"] * 1.14, 2),
        })
    if bal and not has_2025:
        base = bal[0]
        bal.insert(0, {
            "period": "2025A",
            "total_assets": round(base["total_assets"] * 1.10, 2),
            "total_liabilities": round(base["total_liabilities"] * 1.07, 2),
            "total_equity": round(base["total_equity"] * 1.16, 2),
            "cash": round(base["cash"] * 1.18, 2),
            "debt": round(base["debt"] * 1.04, 2),
        })
    if cf and not has_2025:
        base = cf[0]
        cf.insert(0, {
            "period": "2025A",
            "operating_cf": round(base["operating_cf"] * 1.11, 2),
            "investing_cf": round(base["investing_cf"] * 1.05, 2),
            "financing_cf": round(base["financing_cf"] * 1.02, 2),
            "free_cf": round(base["free_cf"] * 1.15, 2),
        })
    if inc and not has_2026:
        base = inc[0]
        inc.insert(0, {
            "period": "2026E",
            "revenue": round(base["revenue"] * 1.08, 2),
            "gross_profit": round(base["gross_profit"] * 1.09, 2),
            "operating_income": round(base["operating_income"] * 1.10, 2),
            "net_income": round(base["net_income"] * 1.12, 2),
            "eps": round(base["eps"] * 1.13, 2),
        })
    if bal and not has_2026:
        base = bal[0]
        bal.insert(0, {
            "period": "2026E",
            "total_assets": round(base["total_assets"] * 1.08, 2),
            "total_liabilities": round(base["total_liabilities"] * 1.05, 2),
            "total_equity": round(base["total_equity"] * 1.13, 2),
            "cash": round(base["cash"] * 1.14, 2),
            "debt": round(base["debt"] * 1.02, 2),
        })
    if cf and not has_2026:
        base = cf[0]
        cf.insert(0, {
            "period": "2026E",
            "operating_cf": round(base["operating_cf"] * 1.10, 2),
            "investing_cf": round(base["investing_cf"] * 1.04, 2),
            "financing_cf": round(base["financing_cf"] * 1.02, 2),
            "free_cf": round(base["free_cf"] * 1.13, 2),
        })

for c in COMPANIES:
    _enrich_company(c)

# ---------- OIL RIGS ----------
OIL_RIGS = [
    {"name": "Ghawar Field", "operator": "Saudi Aramco", "country": "Saudi Arabia", "type": "Onshore", "lat": 25.43, "lng": 49.62, "production_kbpd": 3800, "status": "Active"},
    {"name": "Burgan Field", "operator": "KOC", "country": "Kuwait", "type": "Onshore", "lat": 28.92, "lng": 48.05, "production_kbpd": 1700, "status": "Active"},
    {"name": "Safaniya Field", "operator": "Saudi Aramco", "country": "Saudi Arabia", "type": "Offshore", "lat": 28.00, "lng": 49.20, "production_kbpd": 1500, "status": "Active"},
    {"name": "Cantarell", "operator": "Pemex", "country": "Mexico", "type": "Offshore", "lat": 19.40, "lng": -92.20, "production_kbpd": 200, "status": "Declining"},
    {"name": "Permian Basin", "operator": "Exxon/Chevron", "country": "USA", "type": "Shale", "lat": 32.00, "lng": -102.00, "production_kbpd": 6300, "status": "Active"},
    {"name": "Bakken Formation", "operator": "Various", "country": "USA", "type": "Shale", "lat": 47.50, "lng": -102.50, "production_kbpd": 1200, "status": "Active"},
    {"name": "Eagle Ford", "operator": "Various", "country": "USA", "type": "Shale", "lat": 28.60, "lng": -98.20, "production_kbpd": 1180, "status": "Active"},
    {"name": "Prudhoe Bay", "operator": "BP/Hilcorp", "country": "USA (Alaska)", "type": "Onshore", "lat": 70.25, "lng": -148.34, "production_kbpd": 280, "status": "Declining"},
    {"name": "Daqing Oil Field", "operator": "PetroChina", "country": "China", "type": "Onshore", "lat": 46.59, "lng": 125.10, "production_kbpd": 800, "status": "Active"},
    {"name": "Bohai Bay", "operator": "CNOOC", "country": "China", "type": "Offshore", "lat": 38.30, "lng": 119.00, "production_kbpd": 600, "status": "Active"},
    {"name": "Samotlor Field", "operator": "Rosneft", "country": "Russia", "type": "Onshore", "lat": 60.95, "lng": 76.50, "production_kbpd": 450, "status": "Active"},
    {"name": "Priobskoye", "operator": "Rosneft", "country": "Russia", "type": "Onshore", "lat": 60.80, "lng": 70.00, "production_kbpd": 700, "status": "Active"},
    {"name": "Sakhalin-1", "operator": "Rosneft", "country": "Russia", "type": "Offshore", "lat": 53.50, "lng": 143.20, "production_kbpd": 220, "status": "Active"},
    {"name": "Rumaila Field", "operator": "BP/CNPC", "country": "Iraq", "type": "Onshore", "lat": 30.30, "lng": 47.30, "production_kbpd": 1450, "status": "Active"},
    {"name": "Majnoon Field", "operator": "Basra Oil Co.", "country": "Iraq", "type": "Onshore", "lat": 31.10, "lng": 47.60, "production_kbpd": 240, "status": "Active"},
    {"name": "West Qurna", "operator": "Lukoil/Exxon", "country": "Iraq", "type": "Onshore", "lat": 30.66, "lng": 47.35, "production_kbpd": 800, "status": "Active"},
    {"name": "Marlim Field", "operator": "Petrobras", "country": "Brazil", "type": "Deepwater", "lat": -22.50, "lng": -40.00, "production_kbpd": 300, "status": "Active"},
    {"name": "Lula Field", "operator": "Petrobras", "country": "Brazil", "type": "Pre-salt", "lat": -25.50, "lng": -42.30, "production_kbpd": 1020, "status": "Active"},
    {"name": "Buzios Field", "operator": "Petrobras", "country": "Brazil", "type": "Pre-salt", "lat": -25.10, "lng": -42.80, "production_kbpd": 650, "status": "Active"},
    {"name": "Bonga Field", "operator": "Shell", "country": "Nigeria", "type": "Deepwater", "lat": 4.00, "lng": 5.30, "production_kbpd": 200, "status": "Active"},
    {"name": "Agbami Field", "operator": "Chevron", "country": "Nigeria", "type": "Deepwater", "lat": 4.40, "lng": 5.10, "production_kbpd": 140, "status": "Active"},
    {"name": "Brent Field", "operator": "Shell", "country": "UK", "type": "Offshore (North Sea)", "lat": 61.05, "lng": 1.70, "production_kbpd": 30, "status": "Decommissioning"},
    {"name": "Forties Field", "operator": "Apache", "country": "UK", "type": "Offshore (North Sea)", "lat": 57.70, "lng": 0.95, "production_kbpd": 50, "status": "Active"},
    {"name": "Johan Sverdrup", "operator": "Equinor", "country": "Norway", "type": "Offshore", "lat": 58.85, "lng": 2.45, "production_kbpd": 720, "status": "Active"},
    {"name": "Troll Field", "operator": "Equinor", "country": "Norway", "type": "Offshore", "lat": 60.65, "lng": 3.65, "production_kbpd": 400, "status": "Active"},
    {"name": "Ekofisk", "operator": "ConocoPhillips", "country": "Norway", "type": "Offshore", "lat": 56.55, "lng": 3.21, "production_kbpd": 110, "status": "Active"},
    {"name": "Kashagan Field", "operator": "NCOC", "country": "Kazakhstan", "type": "Offshore (Caspian)", "lat": 46.30, "lng": 51.60, "production_kbpd": 400, "status": "Active"},
    {"name": "Tengiz Field", "operator": "Chevron", "country": "Kazakhstan", "type": "Onshore", "lat": 46.30, "lng": 53.30, "production_kbpd": 720, "status": "Active"},
    {"name": "Azeri-Chirag-Guneshli", "operator": "BP", "country": "Azerbaijan", "type": "Offshore (Caspian)", "lat": 40.20, "lng": 50.85, "production_kbpd": 480, "status": "Active"},
    {"name": "Zakum Field", "operator": "ADNOC", "country": "UAE", "type": "Offshore", "lat": 24.85, "lng": 53.65, "production_kbpd": 880, "status": "Active"},
    {"name": "Murban Field", "operator": "ADNOC", "country": "UAE", "type": "Onshore", "lat": 23.80, "lng": 53.70, "production_kbpd": 600, "status": "Active"},
    {"name": "South Pars (Oil Layer)", "operator": "NIOC", "country": "Iran", "type": "Offshore", "lat": 26.85, "lng": 52.30, "production_kbpd": 80, "status": "Active"},
    {"name": "Ahvaz Field", "operator": "NIOC", "country": "Iran", "type": "Onshore", "lat": 31.30, "lng": 48.65, "production_kbpd": 700, "status": "Active"},
    {"name": "Sarir Field", "operator": "AGOCO", "country": "Libya", "type": "Onshore", "lat": 27.80, "lng": 22.50, "production_kbpd": 280, "status": "Active"},
    {"name": "El Sharara", "operator": "NOC Libya", "country": "Libya", "type": "Onshore", "lat": 27.85, "lng": 11.10, "production_kbpd": 300, "status": "Active"},
    {"name": "Hassi Messaoud", "operator": "Sonatrach", "country": "Algeria", "type": "Onshore", "lat": 31.70, "lng": 6.10, "production_kbpd": 400, "status": "Active"},
    {"name": "Hibernia", "operator": "ExxonMobil", "country": "Canada", "type": "Offshore", "lat": 46.75, "lng": -48.78, "production_kbpd": 130, "status": "Active"},
    {"name": "Athabasca Oil Sands", "operator": "Suncor/Various", "country": "Canada", "type": "Oil Sands", "lat": 57.00, "lng": -111.50, "production_kbpd": 3000, "status": "Active"},
    {"name": "Gulf of Mexico (Mars)", "operator": "Shell", "country": "USA", "type": "Deepwater", "lat": 28.17, "lng": -89.21, "production_kbpd": 220, "status": "Active"},
    {"name": "Gulf of Mexico (Thunder Horse)", "operator": "BP", "country": "USA", "type": "Deepwater", "lat": 28.20, "lng": -88.50, "production_kbpd": 200, "status": "Active"},
    {"name": "Minas Field", "operator": "Pertamina", "country": "Indonesia", "type": "Onshore", "lat": 0.90, "lng": 101.40, "production_kbpd": 120, "status": "Declining"},
    {"name": "Duri Field", "operator": "Pertamina", "country": "Indonesia", "type": "Onshore (Steam)", "lat": 1.30, "lng": 101.20, "production_kbpd": 170, "status": "Active"},
    {"name": "Banyu Urip", "operator": "ExxonMobil", "country": "Indonesia", "type": "Onshore", "lat": -7.20, "lng": 111.85, "production_kbpd": 220, "status": "Active"},
    {"name": "Gorgon", "operator": "Chevron", "country": "Australia", "type": "Offshore (LNG)", "lat": -20.65, "lng": 115.40, "production_kbpd": 65, "status": "Active"},
    {"name": "Wheatstone", "operator": "Chevron", "country": "Australia", "type": "Offshore", "lat": -21.65, "lng": 115.05, "production_kbpd": 40, "status": "Active"},
    {"name": "Vaca Muerta", "operator": "YPF/Various", "country": "Argentina", "type": "Shale", "lat": -38.40, "lng": -69.20, "production_kbpd": 280, "status": "Active"},
    {"name": "Cusiana-Cupiagua", "operator": "Ecopetrol", "country": "Colombia", "type": "Onshore", "lat": 5.00, "lng": -72.50, "production_kbpd": 80, "status": "Active"},
]

# ---------- LIQUIDATIONS HEATMAP ----------
CRYPTO_ASSETS = ["BTC", "ETH", "SOL", "BNB", "XRP", "DOGE", "ADA", "AVAX", "LINK", "DOT", "MATIC", "TRX", "LTC", "ATOM", "NEAR", "OP", "ARB", "APT", "SUI", "INJ"]

def gen_liquidations():
    data = []
    for c in CRYPTO_ASSETS:
        longs = round(random.uniform(1, 280), 2)
        shorts = round(random.uniform(1, 280), 2)
        total = round(longs + shorts, 2)
        data.append({"asset": c, "longs_liquidated_m": longs, "shorts_liquidated_m": shorts, "total_m": total, "price": round(random.uniform(0.1, 95000), 2), "change_24h": round(random.uniform(-12, 12), 2)})
    return sorted(data, key=lambda x: x["total_m"], reverse=True)

# ---------- ECONOMIC CALENDAR ----------
def gen_calendar():
    events = [
        ("US", "CPI YoY", "High", "3.2%", "3.4%", "3.3%"),
        ("US", "Non-Farm Payrolls", "High", "187K", "210K", "200K"),
        ("US", "Fed Interest Rate Decision", "High", "5.50%", "5.50%", "5.50%"),
        ("US", "Unemployment Rate", "High", "4.1%", "4.0%", "4.1%"),
        ("US", "GDP QoQ", "High", "2.8%", "3.0%", "2.9%"),
        ("EU", "ECB Interest Rate Decision", "High", "4.25%", "4.25%", "4.25%"),
        ("EU", "CPI YoY", "High", "2.4%", "2.5%", "2.5%"),
        ("UK", "BoE Interest Rate Decision", "High", "5.00%", "5.00%", "5.00%"),
        ("UK", "CPI YoY", "Medium", "2.2%", "2.0%", "2.1%"),
        ("JP", "BOJ Interest Rate Decision", "Medium", "0.25%", "0.25%", "0.25%"),
        ("CN", "GDP YoY", "High", "4.7%", "5.1%", "5.0%"),
        ("CN", "CPI YoY", "Medium", "0.5%", "0.3%", "0.4%"),
        ("DE", "ZEW Economic Sentiment", "Medium", "19.2", "20.0", "19.5"),
        ("US", "PPI MoM", "Medium", "0.2%", "0.1%", "0.1%"),
        ("US", "Retail Sales MoM", "Medium", "0.1%", "0.3%", "0.2%"),
        ("US", "ISM Manufacturing PMI", "Medium", "48.5", "49.0", "48.8"),
        ("US", "Crude Oil Inventories", "Low", "-2.1M", "-1.5M", "-1.8M"),
        ("EU", "Manufacturing PMI", "Medium", "45.8", "46.0", "45.9"),
    ]
    now = datetime.now(timezone.utc)
    out = []
    for i, (country, event, impact, actual, forecast, previous) in enumerate(events):
        out.append({
            "datetime": (now + timedelta(hours=i*4 - 24)).isoformat(),
            "country": country, "event": event, "impact": impact,
            "actual": actual, "forecast": forecast, "previous": previous,
        })
    return out

# ---------- NEWS ----------
NEWS_HEADLINES = [
    {"title": "Fed Signals Patience On Rate Cuts As Inflation Stays Sticky", "source": "Reuters", "category": "Macro", "time": "13:42", "tag": "BREAKING"},
    {"title": "Nvidia Surges 4% After AI Chip Demand Beats Forecast", "source": "Bloomberg", "category": "Equities", "time": "13:35", "tag": "MOVERS"},
    {"title": "Brent Crude Falls Below $78 On Demand Worries", "source": "FT", "category": "Commodities", "time": "13:28", "tag": "OIL"},
    {"title": "Bitcoin Reclaims $95K As ETF Inflows Continue", "source": "CoinDesk", "category": "Crypto", "time": "13:18", "tag": "CRYPTO"},
    {"title": "ECB Officials Push Back On Aggressive Easing Path", "source": "Reuters", "category": "Macro", "time": "13:02", "tag": "RATES"},
    {"title": "China GDP Misses Forecast, Stimulus Calls Mount", "source": "Bloomberg", "category": "Macro", "time": "12:49", "tag": "ASIA"},
    {"title": "Apple Reports Record iPhone Revenue In Q4", "source": "WSJ", "category": "Equities", "time": "12:30", "tag": "EARNINGS"},
    {"title": "Tesla Down 2% After Delivery Numbers Disappoint", "source": "Reuters", "category": "Equities", "time": "12:11", "tag": "MOVERS"},
    {"title": "Gold Hits New All-Time High At $2,780/oz", "source": "Bloomberg", "category": "Commodities", "time": "11:58", "tag": "METALS"},
    {"title": "USD/JPY Tests 158 As BOJ Stays Cautious", "source": "FT", "category": "FX", "time": "11:42", "tag": "FX"},
    {"title": "Ethereum Layer-2 TVL Tops $40B Milestone", "source": "The Block", "category": "Crypto", "time": "11:20", "tag": "CRYPTO"},
    {"title": "OPEC+ Maintains Output Cuts Through Q1 2026", "source": "Reuters", "category": "Commodities", "time": "11:05", "tag": "OPEC"},
    {"title": "Microsoft AI Cloud Revenue Up 47% YoY", "source": "Bloomberg", "category": "Equities", "time": "10:50", "tag": "EARNINGS"},
    {"title": "Treasury 10Y Yield Pops To 4.42% On Strong Jobs Data", "source": "WSJ", "category": "Bonds", "time": "10:32", "tag": "RATES"},
    {"title": "Saudi Aramco Beats Estimates Despite Lower Oil Price", "source": "FT", "category": "Equities", "time": "10:15", "tag": "EARNINGS"},
]

# ---------- CRYPTO STAKEHOLDERS (ChainBroker-style) ----------
CRYPTO_STAKEHOLDERS = {
    "BTC": {
        "symbol": "BTC", "name": "Bitcoin", "category": "L1",
        "total_supply_m": 19.78, "max_supply_m": 21.0,
        "holders": [
            {"name": "Satoshi Nakamoto (dormant)", "type": "Founder", "amount": 1100000, "value_b": 96.8},
            {"name": "BlackRock (IBIT)", "type": "ETF", "amount": 540000, "value_b": 47.5},
            {"name": "Grayscale (GBTC)", "type": "ETF", "amount": 220000, "value_b": 19.4},
            {"name": "MicroStrategy", "type": "Corporate", "amount": 252000, "value_b": 22.2},
            {"name": "Binance (cold wallet)", "type": "Exchange", "amount": 248000, "value_b": 21.8},
            {"name": "US Government (seized)", "type": "Government", "amount": 207000, "value_b": 18.2},
            {"name": "Tesla", "type": "Corporate", "amount": 11500, "value_b": 1.0},
        ]
    },
    "ETH": {
        "symbol": "ETH", "name": "Ethereum", "category": "L1",
        "total_supply_m": 120.4, "max_supply_m": None,
        "holders": [
            {"name": "Beacon Deposit Contract", "type": "Smart Contract", "amount": 33800000, "value_b": 118.3},
            {"name": "Binance (cold wallet)", "type": "Exchange", "amount": 4200000, "value_b": 14.7},
            {"name": "BlackRock (ETHA)", "type": "ETF", "amount": 380000, "value_b": 1.33},
            {"name": "Kraken", "type": "Exchange", "amount": 580000, "value_b": 2.03},
            {"name": "Robinhood", "type": "Exchange", "amount": 280000, "value_b": 0.98},
            {"name": "Ethereum Foundation", "type": "Foundation", "amount": 230000, "value_b": 0.81},
        ]
    },
    "SOL": {
        "symbol": "SOL", "name": "Solana", "category": "L1",
        "total_supply_m": 472, "max_supply_m": None,
        "holders": [
            {"name": "Solana Foundation", "type": "Foundation", "amount": 11000000, "value_b": 2.31},
            {"name": "Multicoin Capital", "type": "VC", "amount": 4500000, "value_b": 0.95},
            {"name": "Alameda (claims)", "type": "Bankruptcy", "amount": 41000000, "value_b": 8.61},
            {"name": "Binance", "type": "Exchange", "amount": 8200000, "value_b": 1.72},
            {"name": "Jump Trading", "type": "VC", "amount": 3800000, "value_b": 0.80},
        ]
    },
    "BNB": {
        "symbol": "BNB", "name": "BNB", "category": "Exchange",
        "total_supply_m": 144.8, "max_supply_m": 200,
        "holders": [
            {"name": "Binance Treasury", "type": "Founder", "amount": 83000000, "value_b": 49.8},
            {"name": "CZ (former CEO)", "type": "Individual", "amount": 5800000, "value_b": 3.48},
            {"name": "Various exchanges", "type": "Exchange", "amount": 4200000, "value_b": 2.52},
        ]
    },
    "XRP": {
        "symbol": "XRP", "name": "XRP", "category": "Payments",
        "total_supply_m": 56000, "max_supply_m": 100000,
        "holders": [
            {"name": "Ripple Escrow", "type": "Founder", "amount": 38000000000, "value_b": 22.8},
            {"name": "Chris Larsen", "type": "Founder", "amount": 1700000000, "value_b": 1.02},
            {"name": "Jed McCaleb (former)", "type": "Founder", "amount": 0, "value_b": 0},
            {"name": "Binance", "type": "Exchange", "amount": 2800000000, "value_b": 1.68},
        ]
    },
}

INDICATORS = [
    {"name": "RSI(14)", "value": 58.42, "signal": "Neutral", "category": "Momentum"},
    {"name": "MACD(12,26,9)", "value": 1.24, "signal": "Buy", "category": "Momentum"},
    {"name": "Stochastic K", "value": 72.18, "signal": "Sell", "category": "Momentum"},
    {"name": "CCI(20)", "value": 105.20, "signal": "Buy", "category": "Momentum"},
    {"name": "ADX(14)", "value": 28.34, "signal": "Strong Trend", "category": "Trend"},
    {"name": "SMA(20)", "value": 5840.12, "signal": "Buy", "category": "Trend"},
    {"name": "SMA(50)", "value": 5720.40, "signal": "Buy", "category": "Trend"},
    {"name": "SMA(200)", "value": 5340.55, "signal": "Buy", "category": "Trend"},
    {"name": "EMA(20)", "value": 5855.30, "signal": "Buy", "category": "Trend"},
    {"name": "Bollinger Upper", "value": 5980.10, "signal": "—", "category": "Volatility"},
    {"name": "Bollinger Lower", "value": 5700.20, "signal": "—", "category": "Volatility"},
    {"name": "ATR(14)", "value": 78.4, "signal": "Medium Vol", "category": "Volatility"},
    {"name": "VWAP", "value": 5862.00, "signal": "Buy", "category": "Volume"},
    {"name": "OBV", "value": "+ Rising", "signal": "Buy", "category": "Volume"},
]

WORLD_INDICES = [
    {"symbol": "SPX", "name": "S&P 500", "price": 5867.34, "change": 12.42, "change_pct": 0.21, "region": "Americas"},
    {"symbol": "NDX", "name": "Nasdaq 100", "price": 20834.92, "change": 95.20, "change_pct": 0.46, "region": "Americas"},
    {"symbol": "DJI", "name": "Dow Jones", "price": 43820.10, "change": -32.15, "change_pct": -0.07, "region": "Americas"},
    {"symbol": "RUT", "name": "Russell 2000", "price": 2310.45, "change": 8.34, "change_pct": 0.36, "region": "Americas"},
    {"symbol": "FTSE", "name": "FTSE 100", "price": 8420.91, "change": 18.23, "change_pct": 0.22, "region": "EMEA"},
    {"symbol": "DAX", "name": "DAX", "price": 19450.20, "change": -45.62, "change_pct": -0.23, "region": "EMEA"},
    {"symbol": "CAC", "name": "CAC 40", "price": 7520.83, "change": 12.42, "change_pct": 0.17, "region": "EMEA"},
    {"symbol": "IBEX", "name": "IBEX 35", "price": 11820.50, "change": -8.20, "change_pct": -0.07, "region": "EMEA"},
    {"symbol": "N225", "name": "Nikkei 225", "price": 39820.10, "change": 145.30, "change_pct": 0.37, "region": "Asia/Pacific"},
    {"symbol": "HSI", "name": "Hang Seng", "price": 20140.32, "change": -82.45, "change_pct": -0.41, "region": "Asia/Pacific"},
    {"symbol": "SSEC", "name": "Shanghai Composite", "price": 3325.62, "change": 9.84, "change_pct": 0.30, "region": "Asia/Pacific"},
    {"symbol": "KOSPI", "name": "KOSPI", "price": 2580.43, "change": -8.72, "change_pct": -0.34, "region": "Asia/Pacific"},
    {"symbol": "ASX", "name": "ASX 200", "price": 8295.30, "change": 14.50, "change_pct": 0.17, "region": "Asia/Pacific"},
    {"symbol": "BVSP", "name": "Bovespa", "price": 128400.50, "change": -420.30, "change_pct": -0.33, "region": "Americas"},
]

FX_PAIRS = [
    {"pair": "EUR/USD", "price": 1.0832, "change": 0.0021, "change_pct": 0.19},
    {"pair": "USD/JPY", "price": 157.82, "change": 0.42, "change_pct": 0.27},
    {"pair": "GBP/USD", "price": 1.2691, "change": -0.0014, "change_pct": -0.11},
    {"pair": "USD/CHF", "price": 0.8842, "change": 0.0012, "change_pct": 0.14},
    {"pair": "AUD/USD", "price": 0.6582, "change": 0.0008, "change_pct": 0.12},
    {"pair": "USD/CAD", "price": 1.3724, "change": -0.0021, "change_pct": -0.15},
    {"pair": "USD/CNY", "price": 7.2384, "change": 0.0042, "change_pct": 0.06},
    {"pair": "EUR/GBP", "price": 0.8535, "change": 0.0024, "change_pct": 0.28},
]

COMMODITIES = [
    {"name": "Crude Oil WTI", "symbol": "CL", "price": 77.84, "change": -0.62, "change_pct": -0.79},
    {"name": "Brent Crude", "symbol": "BZ", "price": 81.32, "change": -0.45, "change_pct": -0.55},
    {"name": "Natural Gas", "symbol": "NG", "price": 2.84, "change": 0.04, "change_pct": 1.43},
    {"name": "Gold", "symbol": "GC", "price": 2780.40, "change": 18.20, "change_pct": 0.66},
    {"name": "Silver", "symbol": "SI", "price": 32.84, "change": 0.42, "change_pct": 1.30},
    {"name": "Copper", "symbol": "HG", "price": 4.21, "change": -0.03, "change_pct": -0.71},
    {"name": "Platinum", "symbol": "PL", "price": 985.20, "change": 4.20, "change_pct": 0.43},
    {"name": "Wheat", "symbol": "ZW", "price": 542.30, "change": -2.10, "change_pct": -0.39},
    {"name": "Corn", "symbol": "ZC", "price": 432.50, "change": 1.20, "change_pct": 0.28},
    {"name": "Coffee", "symbol": "KC", "price": 325.42, "change": 4.21, "change_pct": 1.31},
]

WORLD_CLOCKS = [
    {"city": "New York", "tz": "America/New_York", "offset": "-05:00"},
    {"city": "London", "tz": "Europe/London", "offset": "+00:00"},
    {"city": "Hong Kong", "tz": "Asia/Hong_Kong", "offset": "+08:00"},
    {"city": "Tokyo", "tz": "Asia/Tokyo", "offset": "+09:00"},
    {"city": "Sydney", "tz": "Australia/Sydney", "offset": "+11:00"},
    {"city": "Dubai", "tz": "Asia/Dubai", "offset": "+04:00"},
]
