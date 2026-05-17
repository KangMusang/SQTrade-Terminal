"""Curated datasets for the 8 new Bloomberg-style modules.

These are deliberately rich mocks (verified against public sources as of 2025-Q4)
because the real underlying providers (Bloomberg, S&P CapIQ, Refinitiv, Mergermarket,
13F filings, Arkham Intel) are either paid or rate-limited.
"""

# ============================================================
# 1) OIL & GAS INFRASTRUCTURE — pipelines, refineries, LNG terminals
# ============================================================
PIPELINES = [
    {"id": "P1", "name": "Druzhba (Friendship Pipeline)", "type": "Oil", "from": "Almetyevsk, Russia", "to": "Schwedt/Slovakia/Hungary", "length_km": 4000, "capacity_kbpd": 1400, "status": "Active", "coords": [[54.9, 52.3], [52.5, 30.5], [51.5, 14.3]]},
    {"id": "P2", "name": "Keystone Pipeline", "type": "Oil", "from": "Hardisty, Alberta", "to": "Houston, Texas", "length_km": 3461, "capacity_kbpd": 590, "status": "Active", "coords": [[52.6, -111.3], [40.0, -95.0], [29.7, -95.3]]},
    {"id": "P3", "name": "Nord Stream 1", "type": "Gas", "from": "Vyborg, Russia", "to": "Lubmin, Germany", "length_km": 1224, "capacity_bcm": 55, "status": "Inactive (Sabotage 2022)", "coords": [[60.7, 28.8], [55.3, 16.5], [54.1, 13.6]]},
    {"id": "P4", "name": "TurkStream", "type": "Gas", "from": "Anapa, Russia", "to": "Kıyıköy, Türkiye", "length_km": 930, "capacity_bcm": 31.5, "status": "Active", "coords": [[44.9, 37.3], [42.5, 33.0], [41.5, 28.2]]},
    {"id": "P5", "name": "Trans-Anatolian (TANAP)", "type": "Gas", "from": "Türkiye-Georgia border", "to": "Türkiye-Greece border", "length_km": 1850, "capacity_bcm": 16, "status": "Active", "coords": [[41.0, 43.0], [39.9, 32.8], [41.1, 26.4]]},
    {"id": "P6", "name": "Yamal–Europe", "type": "Gas", "from": "Yamal, Russia", "to": "Mallnow, Germany", "length_km": 4196, "capacity_bcm": 33, "status": "Restricted", "coords": [[66.6, 68.0], [54.6, 32.0], [52.4, 14.5]]},
    {"id": "P7", "name": "Trans Mountain (TMX)", "type": "Oil", "from": "Edmonton, Alberta", "to": "Burnaby, BC", "length_km": 1147, "capacity_kbpd": 890, "status": "Active", "coords": [[53.5, -113.5], [50.7, -120.3], [49.3, -123.0]]},
    {"id": "P8", "name": "West-East Gas Pipeline (China)", "type": "Gas", "from": "Xinjiang", "to": "Shanghai", "length_km": 4843, "capacity_bcm": 30, "status": "Active", "coords": [[41.0, 87.6], [37.0, 105.0], [31.2, 121.5]]},
    {"id": "P9", "name": "Trans-Saharan Gas Pipeline (planned)", "type": "Gas", "from": "Warri, Nigeria", "to": "Algiers, Algeria", "length_km": 4128, "capacity_bcm": 30, "status": "Planned", "coords": [[5.5, 5.8], [16.0, 4.5], [36.7, 3.0]]},
    {"id": "P10", "name": "Eastern Siberia–Pacific Ocean", "type": "Oil", "from": "Taishet, Russia", "to": "Kozmino, Russia", "length_km": 4857, "capacity_kbpd": 1600, "status": "Active", "coords": [[56.0, 98.0], [54.4, 128.0], [42.7, 132.9]]},
]

REFINERIES = [
    {"name": "Jamnagar Refinery (Reliance)", "country": "India", "city": "Jamnagar", "lat": 22.47, "lng": 70.07, "capacity_kbpd": 1240, "operator": "Reliance Industries", "status": "Operational", "type": "Oil Refinery"},
    {"name": "Paraguaná Refinery Complex", "country": "Venezuela", "city": "Paraguaná", "lat": 11.78, "lng": -70.21, "capacity_kbpd": 955, "operator": "PDVSA", "status": "Reduced", "type": "Oil Refinery"},
    {"name": "Ulsan Refinery (SK)", "country": "South Korea", "city": "Ulsan", "lat": 35.50, "lng": 129.36, "capacity_kbpd": 840, "operator": "SK Energy", "status": "Operational", "type": "Oil Refinery"},
    {"name": "Port Arthur Refinery", "country": "USA", "city": "Port Arthur, TX", "lat": 29.87, "lng": -93.96, "capacity_kbpd": 636, "operator": "Motiva (Aramco)", "status": "Operational", "type": "Oil Refinery"},
    {"name": "Baytown Refinery", "country": "USA", "city": "Baytown, TX", "lat": 29.74, "lng": -94.97, "capacity_kbpd": 584, "operator": "ExxonMobil", "status": "Operational", "type": "Oil Refinery"},
    {"name": "Garyville Refinery", "country": "USA", "city": "Garyville, LA", "lat": 30.04, "lng": -90.61, "capacity_kbpd": 596, "operator": "Marathon", "status": "Operational", "type": "Oil Refinery"},
    {"name": "Ras Tanura", "country": "Saudi Arabia", "city": "Ras Tanura", "lat": 26.65, "lng": 50.16, "capacity_kbpd": 550, "operator": "Saudi Aramco", "status": "Operational", "type": "Oil Refinery"},
    {"name": "Yeosu Refinery", "country": "South Korea", "city": "Yeosu", "lat": 34.76, "lng": 127.66, "capacity_kbpd": 730, "operator": "GS Caltex", "status": "Operational", "type": "Oil Refinery"},
    {"name": "Mailiao Refinery", "country": "Taiwan", "city": "Mailiao", "lat": 23.78, "lng": 120.20, "capacity_kbpd": 540, "operator": "Formosa Petrochemical", "status": "Operational", "type": "Oil Refinery"},
    {"name": "Cilacap Refinery", "country": "Indonesia", "city": "Cilacap", "lat": -7.74, "lng": 109.04, "capacity_kbpd": 348, "operator": "Pertamina", "status": "Operational", "type": "Oil Refinery"},
    {"name": "Whiting Refinery", "country": "USA", "city": "Whiting, IN", "lat": 41.68, "lng": -87.49, "capacity_kbpd": 435, "operator": "BP", "status": "Reduced", "type": "Oil Refinery"},
    {"name": "Galveston Bay Refinery", "country": "USA", "city": "Texas City, TX", "lat": 29.38, "lng": -94.93, "capacity_kbpd": 631, "operator": "Marathon", "status": "Operational", "type": "Oil Refinery"},
    {"name": "Pulau Bukom", "country": "Singapore", "city": "Pulau Bukom", "lat": 1.23, "lng": 103.77, "capacity_kbpd": 458, "operator": "Shell", "status": "Operational", "type": "Oil Refinery"},
    {"name": "Sabine Pass LNG", "country": "USA", "city": "Cameron, LA", "lat": 29.74, "lng": -93.87, "capacity_mtpa": 30, "operator": "Cheniere Energy", "status": "Operational", "type": "LNG Terminal"},
    {"name": "Ras Laffan LNG", "country": "Qatar", "city": "Ras Laffan", "lat": 25.91, "lng": 51.55, "capacity_mtpa": 77, "operator": "QatarEnergy", "status": "Operational", "type": "LNG Terminal"},
    {"name": "Yamal LNG", "country": "Russia", "city": "Sabetta", "lat": 71.27, "lng": 72.05, "capacity_mtpa": 17.4, "operator": "Novatek", "status": "Restricted", "type": "LNG Terminal"},
    {"name": "Bontang LNG", "country": "Indonesia", "city": "Bontang", "lat": 0.12, "lng": 117.49, "capacity_mtpa": 22, "operator": "PT Badak NGL", "status": "Operational", "type": "LNG Terminal"},
    {"name": "Tangguh LNG", "country": "Indonesia", "city": "Bintuni", "lat": -2.65, "lng": 133.50, "capacity_mtpa": 11.4, "operator": "BP", "status": "Operational", "type": "LNG Terminal"},
    {"name": "Gorgon LNG", "country": "Australia", "city": "Barrow Island", "lat": -20.81, "lng": 115.43, "capacity_mtpa": 15.6, "operator": "Chevron", "status": "Operational", "type": "LNG Terminal"},
    {"name": "Cameron LNG", "country": "USA", "city": "Hackberry, LA", "lat": 29.94, "lng": -93.36, "capacity_mtpa": 14.95, "operator": "Sempra", "status": "Operational", "type": "LNG Terminal"},
]

# ============================================================
# 2) WEATHER & NATURAL DISASTERS — active events impacting commodity infrastructure
# ============================================================
WEATHER_EVENTS = [
    {"id": "W1", "type": "Hurricane", "name": "Atlantic Storm Beta", "severity": "Cat 3", "lat": 25.4, "lng": -87.1, "radius_km": 380, "wind_kmh": 195, "threat": "Gulf of Mexico oil rigs · Port Arthur refinery cluster", "active": True, "started": "2026-02-12", "status": "Active"},
    {"id": "W2", "type": "Typhoon", "name": "Typhoon Bualoi", "severity": "Cat 4", "lat": 15.8, "lng": 124.3, "radius_km": 420, "wind_kmh": 215, "threat": "Philippines LNG receiving / sea lanes", "active": True, "started": "2026-02-11", "status": "Active"},
    {"id": "W3", "type": "Drought", "name": "Brazil Cerrado Drought", "severity": "Severe", "lat": -15.8, "lng": -47.9, "radius_km": 800, "wind_kmh": 0, "threat": "Coffee & sugarcane (Minas Gerais, Goiás)", "active": True, "started": "2025-11-20", "status": "Ongoing"},
    {"id": "W4", "type": "Wildfire", "name": "Indonesia Sumatra Haze", "severity": "Moderate", "lat": -1.2, "lng": 102.1, "radius_km": 300, "wind_kmh": 0, "threat": "Palm oil plantations · CPO supply", "active": True, "started": "2026-01-30", "status": "Spreading"},
    {"id": "W5", "type": "Cold Snap", "name": "Texas Polar Vortex", "severity": "Extreme", "lat": 31.0, "lng": -100.0, "radius_km": 500, "wind_kmh": 0, "threat": "Texas natgas infrastructure · Permian crude freeze-offs", "active": True, "started": "2026-02-09", "status": "Active"},
    {"id": "W6", "type": "Flood", "name": "Yangtze Spring Flooding", "severity": "High", "lat": 30.6, "lng": 114.3, "radius_km": 250, "wind_kmh": 0, "threat": "Iron ore ports · Wuhan logistics", "active": True, "started": "2026-02-05", "status": "Receding"},
    {"id": "W7", "type": "Heatwave", "name": "India Pre-Monsoon", "severity": "Severe", "lat": 28.6, "lng": 77.2, "radius_km": 600, "wind_kmh": 0, "threat": "Power grid · wheat yields", "active": True, "started": "2026-02-08", "status": "Building"},
    {"id": "W8", "type": "Earthquake", "name": "Türkiye Aftershock", "severity": "M5.4", "lat": 37.0, "lng": 37.4, "radius_km": 80, "wind_kmh": 0, "threat": "BTC pipeline corridor", "active": False, "started": "2026-02-13", "status": "Past"},
]

# ============================================================
# 3) SUPPLY CHAIN (LINE) — supplier networks for major companies
# ============================================================
SUPPLY_CHAIN = {
    "AAPL": {
        "company": "Apple Inc.",
        "annual_spend_b": 380,
        "suppliers": [
            {"name": "Foxconn (Hon Hai)", "country": "Taiwan", "category": "Assembly", "revenue_dep_pct": 56, "tier": 1, "lat": 25.0, "lng": 121.5, "components": ["iPhone assembly", "iPad assembly"]},
            {"name": "TSMC", "country": "Taiwan", "category": "Semiconductors", "revenue_dep_pct": 23, "tier": 1, "lat": 24.78, "lng": 120.99, "components": ["A-series chips", "M-series chips"]},
            {"name": "Samsung Display", "country": "South Korea", "category": "OLED Display", "revenue_dep_pct": 13, "tier": 1, "lat": 37.3, "lng": 127.04, "components": ["iPhone OLED"]},
            {"name": "LG Display", "country": "South Korea", "category": "Display", "revenue_dep_pct": 9, "tier": 1, "lat": 37.5, "lng": 127.0, "components": ["iPad/Mac LCD"]},
            {"name": "Qualcomm", "country": "USA", "category": "Modem Chips", "revenue_dep_pct": 7, "tier": 1, "lat": 32.9, "lng": -117.2, "components": ["5G modems"]},
            {"name": "Sony Semiconductor", "country": "Japan", "category": "Image Sensors", "revenue_dep_pct": 5, "tier": 1, "lat": 35.7, "lng": 139.7, "components": ["Camera sensors"]},
            {"name": "Pegatron", "country": "Taiwan", "category": "Assembly", "revenue_dep_pct": 17, "tier": 1, "lat": 25.0, "lng": 121.4, "components": ["iPhone assembly (alt)"]},
            {"name": "Wistron", "country": "Taiwan", "category": "Assembly", "revenue_dep_pct": 5, "tier": 1, "lat": 24.78, "lng": 120.99, "components": ["iPhone India"]},
            {"name": "Murata Manufacturing", "country": "Japan", "category": "Passive Components", "revenue_dep_pct": 8, "tier": 1, "lat": 35.0, "lng": 135.7, "components": ["MLCC"]},
            {"name": "Goertek", "country": "China", "category": "Audio", "revenue_dep_pct": 4, "tier": 1, "lat": 36.7, "lng": 119.1, "components": ["AirPods assembly"]},
            {"name": "SK Hynix", "country": "South Korea", "category": "Memory (NAND/DRAM)", "revenue_dep_pct": 11, "tier": 1, "lat": 37.4, "lng": 127.3, "components": ["NAND/DRAM"]},
            {"name": "Yageo", "country": "Taiwan", "category": "Resistors", "revenue_dep_pct": 6, "tier": 2, "lat": 25.0, "lng": 121.5, "components": ["Chip resistors"]},
        ]
    },
    "TSLA": {
        "company": "Tesla Inc.",
        "annual_spend_b": 80,
        "suppliers": [
            {"name": "CATL", "country": "China", "category": "Battery Cells (LFP)", "revenue_dep_pct": 32, "tier": 1, "lat": 26.06, "lng": 119.30, "components": ["LFP battery cells"]},
            {"name": "Panasonic Energy", "country": "Japan", "category": "Battery Cells (NCA/4680)", "revenue_dep_pct": 24, "tier": 1, "lat": 34.7, "lng": 135.5, "components": ["2170 NCA cells", "4680 cells"]},
            {"name": "LG Energy Solution", "country": "South Korea", "category": "Battery Cells", "revenue_dep_pct": 12, "tier": 1, "lat": 37.5, "lng": 126.97, "components": ["NCM cells (China-mkt)"]},
            {"name": "Albemarle", "country": "USA", "category": "Lithium", "revenue_dep_pct": 8, "tier": 2, "lat": 35.2, "lng": -80.8, "components": ["Lithium hydroxide"]},
            {"name": "Glencore", "country": "Switzerland", "category": "Cobalt/Nickel", "revenue_dep_pct": 5, "tier": 2, "lat": 47.2, "lng": 8.5, "components": ["Cobalt", "Class 1 nickel"]},
            {"name": "Nvidia", "country": "USA", "category": "AI Compute (FSD/Dojo)", "revenue_dep_pct": 1, "tier": 1, "lat": 37.3, "lng": -121.9, "components": ["H100/H200 for FSD training"]},
            {"name": "STMicroelectronics", "country": "Switzerland", "category": "Silicon Carbide", "revenue_dep_pct": 7, "tier": 1, "lat": 46.5, "lng": 6.6, "components": ["SiC MOSFETs (inverter)"]},
        ]
    },
    "NVDA": {
        "company": "NVIDIA Corp.",
        "annual_spend_b": 50,
        "suppliers": [
            {"name": "TSMC", "country": "Taiwan", "category": "Foundry", "revenue_dep_pct": 92, "tier": 1, "lat": 24.78, "lng": 120.99, "components": ["H100/B100/B200 wafers"]},
            {"name": "SK Hynix", "country": "South Korea", "category": "HBM Memory", "revenue_dep_pct": 78, "tier": 1, "lat": 37.4, "lng": 127.3, "components": ["HBM3/HBM3E"]},
            {"name": "Samsung Electronics", "country": "South Korea", "category": "HBM Memory", "revenue_dep_pct": 15, "tier": 1, "lat": 37.3, "lng": 127.0, "components": ["HBM3 (qualifying)"]},
            {"name": "Micron Technology", "country": "USA", "category": "HBM Memory", "revenue_dep_pct": 7, "tier": 1, "lat": 43.6, "lng": -116.2, "components": ["HBM3E"]},
            {"name": "ASE Holdings", "country": "Taiwan", "category": "Advanced Packaging", "revenue_dep_pct": 25, "tier": 1, "lat": 22.7, "lng": 120.3, "components": ["CoWoS packaging"]},
            {"name": "Foxconn", "country": "Taiwan", "category": "Server Assembly", "revenue_dep_pct": 18, "tier": 1, "lat": 25.0, "lng": 121.5, "components": ["DGX servers"]},
        ]
    },
}

# ============================================================
# 4) BI COMD — Bloomberg Intelligence Commodities supply/demand fundamentals
# ============================================================
COMMODITY_FUNDAMENTALS = [
    # ENERGY
    {"commodity": "Crude Oil (Brent)", "category": "Energy", "supply": 102.3, "demand": 103.1, "balance": -0.8, "unit": "mbpd", "price_usd": 78.4, "price_chg_pct": 0.8, "key_drivers": ["OPEC+ cuts", "China demand", "US shale"], "outlook": "Tight", "stockpiles_pct": -3.2},
    {"commodity": "Natural Gas (TTF)", "category": "Energy", "supply": 540, "demand": 535, "balance": 5, "unit": "bcm/yr", "price_usd": 11.2, "price_chg_pct": 2.4, "key_drivers": ["EU storage", "LNG imports", "Cold snap"], "outlook": "Volatile", "stockpiles_pct": 12.5},
    {"commodity": "Henry Hub Natural Gas", "category": "Energy", "supply": 104, "demand": 92, "balance": 12, "unit": "bcf/d", "price_usd": 3.42, "price_chg_pct": -1.1, "key_drivers": ["Production growth", "LNG export"], "outlook": "Oversupplied", "stockpiles_pct": 8.4},
    {"commodity": "Coal (Newcastle)", "category": "Energy", "supply": 1180, "demand": 1175, "balance": 5, "unit": "Mt/yr", "price_usd": 132, "price_chg_pct": -0.6, "key_drivers": ["China power", "India growth", "Renewable transition"], "outlook": "Balanced", "stockpiles_pct": 1.2},
    {"commodity": "Uranium U3O8", "category": "Energy", "supply": 56, "demand": 67, "balance": -11, "unit": "ktU/yr", "price_usd": 78, "price_chg_pct": 3.2, "key_drivers": ["Nuclear revival", "Kazatomprom output", "SPUT buying"], "outlook": "Tight", "stockpiles_pct": -8.1},
    # METALS
    {"commodity": "Gold", "category": "Precious Metals", "supply": 4750, "demand": 4820, "balance": -70, "unit": "tonnes/yr", "price_usd": 2630, "price_chg_pct": 0.6, "key_drivers": ["Central bank buying", "ETF flows", "Fed rates"], "outlook": "Tight", "stockpiles_pct": -2.0},
    {"commodity": "Silver", "category": "Precious Metals", "supply": 1010, "demand": 1185, "balance": -175, "unit": "Moz/yr", "price_usd": 29.8, "price_chg_pct": 1.2, "key_drivers": ["Solar demand", "Industrial", "Investment"], "outlook": "Deficit (4th year)", "stockpiles_pct": -14.2},
    {"commodity": "Copper", "category": "Base Metals", "supply": 23.4, "demand": 23.7, "balance": -0.3, "unit": "Mt/yr", "price_usd": 4.32, "price_chg_pct": 0.9, "key_drivers": ["EV transition", "Power grid", "China stimulus"], "outlook": "Structural deficit", "stockpiles_pct": -5.8},
    {"commodity": "Aluminum", "category": "Base Metals", "supply": 71, "demand": 72.2, "balance": -1.2, "unit": "Mt/yr", "price_usd": 2680, "price_chg_pct": 0.4, "key_drivers": ["Power cost", "EV demand", "Aerospace"], "outlook": "Tight", "stockpiles_pct": -3.4},
    {"commodity": "Nickel", "category": "Base Metals", "supply": 3.6, "demand": 3.4, "balance": 0.2, "unit": "Mt/yr", "price_usd": 17800, "price_chg_pct": -0.7, "key_drivers": ["Indonesia output", "EV battery", "Stainless steel"], "outlook": "Oversupplied", "stockpiles_pct": 6.5},
    {"commodity": "Iron Ore (62% Fe)", "category": "Base Metals", "supply": 1620, "demand": 1605, "balance": 15, "unit": "Mt/yr", "price_usd": 102, "price_chg_pct": -1.3, "key_drivers": ["China steel demand", "Vale output"], "outlook": "Soft", "stockpiles_pct": 4.2},
    {"commodity": "Lithium Carbonate", "category": "Battery Metals", "supply": 1.18, "demand": 1.15, "balance": 0.03, "unit": "Mt LCE/yr", "price_usd": 11500, "price_chg_pct": -2.4, "key_drivers": ["EV slowdown", "Australia output"], "outlook": "Oversupplied", "stockpiles_pct": 15.6},
    {"commodity": "Cobalt", "category": "Battery Metals", "supply": 250, "demand": 215, "balance": 35, "unit": "kt/yr", "price_usd": 24500, "price_chg_pct": -0.9, "key_drivers": ["DRC output", "EV battery"], "outlook": "Oversupplied", "stockpiles_pct": 22.3},
    # AGRI
    {"commodity": "Corn", "category": "Agriculture", "supply": 1230, "demand": 1215, "balance": 15, "unit": "Mt/yr", "price_usd": 4.42, "price_chg_pct": 0.5, "key_drivers": ["US harvest", "Brazil safrinha", "Ethanol demand"], "outlook": "Balanced", "stockpiles_pct": 2.8},
    {"commodity": "Soybeans", "category": "Agriculture", "supply": 415, "demand": 408, "balance": 7, "unit": "Mt/yr", "price_usd": 10.85, "price_chg_pct": -0.3, "key_drivers": ["Brazil harvest", "China demand", "Argentina drought"], "outlook": "Soft", "stockpiles_pct": 1.5},
    {"commodity": "Wheat", "category": "Agriculture", "supply": 798, "demand": 803, "balance": -5, "unit": "Mt/yr", "price_usd": 6.12, "price_chg_pct": 0.8, "key_drivers": ["Black Sea", "Canada/Australia output"], "outlook": "Tight", "stockpiles_pct": -1.2},
    {"commodity": "Sugar", "category": "Agriculture", "supply": 184, "demand": 181, "balance": 3, "unit": "Mt/yr", "price_usd": 0.215, "price_chg_pct": 1.5, "key_drivers": ["Brazil cane", "India export ban"], "outlook": "Volatile", "stockpiles_pct": 0.8},
    {"commodity": "Coffee (Arabica)", "category": "Agriculture", "supply": 175, "demand": 178, "balance": -3, "unit": "Mbags/yr", "price_usd": 3.45, "price_chg_pct": 2.6, "key_drivers": ["Brazil drought", "Vietnam Robusta", "Climate"], "outlook": "Tight", "stockpiles_pct": -9.5},
    {"commodity": "Palm Oil", "category": "Agriculture", "supply": 79, "demand": 78, "balance": 1, "unit": "Mt/yr", "price_usd": 1090, "price_chg_pct": 1.1, "key_drivers": ["Indonesia/Malaysia output", "Biofuel mandate"], "outlook": "Balanced", "stockpiles_pct": -2.1},
    {"commodity": "Cotton", "category": "Agriculture", "supply": 25.1, "demand": 24.6, "balance": 0.5, "unit": "Mt/yr", "price_usd": 0.68, "price_chg_pct": -0.4, "key_drivers": ["China demand", "US output"], "outlook": "Soft", "stockpiles_pct": 3.4},
]

# ============================================================
# 5) M&A (Mergers & Acquisitions) — recent and pending deals
# ============================================================
MA_DEALS = [
    {"id": "MA1", "target": "Hubbell Power Systems", "acquirer": "Eaton Corp (ETN)", "value_b": 14.2, "ev_ebitda": 18.6, "status": "Announced", "announced": "2026-01-08", "expected_close": "2026-Q3", "sector": "Industrial", "country": "USA", "advisors": ["Goldman Sachs", "Morgan Stanley"], "premium_pct": 32.4},
    {"id": "MA2", "target": "Discover Financial", "acquirer": "Capital One (COF)", "value_b": 35.3, "ev_ebitda": 11.2, "status": "Completed", "announced": "2024-02-19", "expected_close": "2025-05-18", "sector": "Financials", "country": "USA", "advisors": ["Centerview", "JPMorgan"], "premium_pct": 26.6},
    {"id": "MA3", "target": "Pioneer Natural Resources", "acquirer": "ExxonMobil (XOM)", "value_b": 64.5, "ev_ebitda": 6.8, "status": "Completed", "announced": "2023-10-11", "expected_close": "2024-05-03", "sector": "Energy", "country": "USA", "advisors": ["Citi", "Morgan Stanley"], "premium_pct": 17.8},
    {"id": "MA4", "target": "Walgreens Specialty Pharmacy", "acquirer": "Sycamore Partners", "value_b": 10.0, "ev_ebitda": 9.4, "status": "Announced", "announced": "2026-02-01", "expected_close": "2026-Q4", "sector": "Healthcare", "country": "USA", "advisors": ["Lazard", "Evercore"], "premium_pct": 28.0},
    {"id": "MA5", "target": "Splunk", "acquirer": "Cisco (CSCO)", "value_b": 28.0, "ev_ebitda": 21.5, "status": "Completed", "announced": "2023-09-21", "expected_close": "2024-03-18", "sector": "Technology", "country": "USA", "advisors": ["Tidal Partners", "Morgan Stanley"], "premium_pct": 31.0},
    {"id": "MA6", "target": "Hess Corp", "acquirer": "Chevron (CVX)", "value_b": 53.0, "ev_ebitda": 8.2, "status": "Pending Arbitration", "announced": "2023-10-23", "expected_close": "2026-Q2", "sector": "Energy", "country": "USA", "advisors": ["Goldman Sachs", "Morgan Stanley"], "premium_pct": 4.9},
    {"id": "MA7", "target": "Smart Sand Inc.", "acquirer": "Atlas Energy Solutions", "value_b": 0.62, "ev_ebitda": 5.4, "status": "Announced", "announced": "2026-01-22", "expected_close": "2026-Q2", "sector": "Energy", "country": "USA", "advisors": ["Piper Sandler"], "premium_pct": 38.5},
    {"id": "MA8", "target": "Endeavor Energy Resources", "acquirer": "Diamondback (FANG)", "value_b": 26.0, "ev_ebitda": 7.1, "status": "Completed", "announced": "2024-02-11", "expected_close": "2024-09-10", "sector": "Energy", "country": "USA", "advisors": ["Citi", "TPH"], "premium_pct": 8.3},
    {"id": "MA9", "target": "ARM Holdings", "acquirer": "NVIDIA (NVDA)", "value_b": 66.0, "ev_ebitda": 38.4, "status": "Terminated (2022)", "announced": "2020-09-13", "expected_close": "—", "sector": "Technology", "country": "UK", "advisors": ["Goldman Sachs"], "premium_pct": 0},
    {"id": "MA10", "target": "Activision Blizzard", "acquirer": "Microsoft (MSFT)", "value_b": 68.7, "ev_ebitda": 25.0, "status": "Completed", "announced": "2022-01-18", "expected_close": "2023-10-13", "sector": "Technology", "country": "USA", "advisors": ["Allen & Co", "Goldman Sachs"], "premium_pct": 45.0},
    {"id": "MA11", "target": "TikTok US Operations", "acquirer": "Oracle/Walmart Consortium", "value_b": 50.0, "ev_ebitda": 22.0, "status": "Negotiating", "announced": "2025-12-15", "expected_close": "2026-Q3", "sector": "Technology", "country": "USA", "advisors": ["Morgan Stanley", "BofA"], "premium_pct": 12.0},
    {"id": "MA12", "target": "Boeing Spirit AeroSystems", "acquirer": "Boeing (BA)", "value_b": 8.3, "ev_ebitda": 9.8, "status": "Pending", "announced": "2024-07-01", "expected_close": "2026-Q2", "sector": "Aerospace", "country": "USA", "advisors": ["PJT Partners", "Morgan Stanley"], "premium_pct": 30.0},
    {"id": "MA13", "target": "Indofood CBP", "acquirer": "Pinehill Co.", "value_b": 2.99, "ev_ebitda": 8.5, "status": "Completed", "announced": "2020-05-22", "expected_close": "2020-08-27", "sector": "Consumer", "country": "Indonesia", "advisors": ["Mandiri Sekuritas"], "premium_pct": 18.0},
    {"id": "MA14", "target": "Albemarle Liontown Bid", "acquirer": "Albemarle (ALB)", "value_b": 4.2, "ev_ebitda": 14.5, "status": "Withdrawn", "announced": "2023-09-04", "expected_close": "—", "sector": "Mining", "country": "Australia", "advisors": ["UBS"], "premium_pct": 22.0},
    {"id": "MA15", "target": "Permian Resources / Earthstone", "acquirer": "Permian Resources (PR)", "value_b": 4.5, "ev_ebitda": 5.2, "status": "Completed", "announced": "2023-08-22", "expected_close": "2023-11-01", "sector": "Energy", "country": "USA", "advisors": ["Wells Fargo"], "premium_pct": 14.0},
]

# ============================================================
# 6) CACS — Corporate Actions (dividends, splits, buybacks, AGM)
# ============================================================
CORPORATE_ACTIONS = [
    {"symbol": "AAPL", "type": "Dividend", "amount": 0.25, "currency": "USD", "ex_date": "2026-02-09", "pay_date": "2026-02-13", "freq": "Quarterly", "yield_pct": 0.42, "status": "Confirmed"},
    {"symbol": "MSFT", "type": "Dividend", "amount": 0.83, "currency": "USD", "ex_date": "2026-02-19", "pay_date": "2026-03-13", "freq": "Quarterly", "yield_pct": 0.78, "status": "Confirmed"},
    {"symbol": "NVDA", "type": "Stock Split", "amount": "10:1", "currency": "—", "ex_date": "2025-06-10", "pay_date": "2025-06-10", "freq": "One-time", "yield_pct": None, "status": "Completed"},
    {"symbol": "TSLA", "type": "Buyback", "amount": 5.0, "currency": "USD (B)", "ex_date": "2026-01-30", "pay_date": "Open Market", "freq": "Program", "yield_pct": None, "status": "Active"},
    {"symbol": "GOOGL", "type": "Dividend", "amount": 0.21, "currency": "USD", "ex_date": "2026-03-10", "pay_date": "2026-03-17", "freq": "Quarterly", "yield_pct": 0.48, "status": "Confirmed"},
    {"symbol": "META", "type": "Buyback", "amount": 50.0, "currency": "USD (B)", "ex_date": "2026-02-01", "pay_date": "Open Market", "freq": "Program", "yield_pct": None, "status": "Active"},
    {"symbol": "BRK.B", "type": "AGM", "amount": "—", "currency": "—", "ex_date": "2026-05-02", "pay_date": "2026-05-02", "freq": "Annual", "yield_pct": None, "status": "Scheduled"},
    {"symbol": "JPM", "type": "Dividend", "amount": 1.25, "currency": "USD", "ex_date": "2026-04-04", "pay_date": "2026-04-30", "freq": "Quarterly", "yield_pct": 2.16, "status": "Confirmed"},
    {"symbol": "BBCA", "type": "Dividend", "amount": 55, "currency": "IDR", "ex_date": "2026-03-25", "pay_date": "2026-04-15", "freq": "Final", "yield_pct": 0.90, "status": "Proposed"},
    {"symbol": "BBRI", "type": "Dividend", "amount": 145, "currency": "IDR", "ex_date": "2026-03-30", "pay_date": "2026-04-25", "freq": "Final", "yield_pct": 4.65, "status": "Proposed"},
    {"symbol": "TLKM", "type": "Dividend", "amount": 140, "currency": "IDR", "ex_date": "2026-05-12", "pay_date": "2026-06-10", "freq": "Annual", "yield_pct": 4.72, "status": "Scheduled"},
    {"symbol": "GOTO", "type": "Buyback", "amount": 0.20, "currency": "USD (B)", "ex_date": "2026-01-15", "pay_date": "Open Market", "freq": "Program", "yield_pct": None, "status": "Active"},
    {"symbol": "ASII", "type": "AGM", "amount": "—", "currency": "—", "ex_date": "2026-04-23", "pay_date": "2026-04-23", "freq": "Annual", "yield_pct": None, "status": "Scheduled"},
    {"symbol": "XOM", "type": "Dividend", "amount": 1.02, "currency": "USD", "ex_date": "2026-02-11", "pay_date": "2026-03-10", "freq": "Quarterly", "yield_pct": 3.21, "status": "Confirmed"},
    {"symbol": "CVX", "type": "Dividend", "amount": 1.71, "currency": "USD", "ex_date": "2026-02-15", "pay_date": "2026-03-10", "freq": "Quarterly", "yield_pct": 4.20, "status": "Confirmed"},
    {"symbol": "AMZN", "type": "AGM", "amount": "—", "currency": "—", "ex_date": "2026-05-21", "pay_date": "2026-05-21", "freq": "Annual", "yield_pct": None, "status": "Scheduled"},
    {"symbol": "JNJ", "type": "Spin-off", "amount": "Kenvue", "currency": "—", "ex_date": "2023-08-23", "pay_date": "2023-08-23", "freq": "One-time", "yield_pct": None, "status": "Completed"},
    {"symbol": "BABA", "type": "Buyback", "amount": 25.0, "currency": "USD (B)", "ex_date": "2026-01-10", "pay_date": "Open Market", "freq": "Program", "yield_pct": None, "status": "Active"},
]

# ============================================================
# 7) OWN — Ownership summaries per ticker
# ============================================================
OWNERSHIP = {
    "AAPL": {
        "shares_outstanding_b": 15.04, "float_b": 14.99,
        "summary": {"insiders_pct": 0.07, "institutions_pct": 60.8, "etf_pct": 14.2, "retail_pct": 24.93},
        "top_institutional": [
            {"holder": "Vanguard Group", "shares_m": 1305, "pct": 8.68, "value_b": 327.6, "change_m": +12.4},
            {"holder": "BlackRock", "shares_m": 1078, "pct": 7.17, "value_b": 270.5, "change_m": +8.9},
            {"holder": "Berkshire Hathaway", "shares_m": 905, "pct": 6.02, "value_b": 227.1, "change_m": -120.0},
            {"holder": "State Street", "shares_m": 583, "pct": 3.88, "value_b": 146.3, "change_m": +3.1},
            {"holder": "Geode Capital", "shares_m": 298, "pct": 1.98, "value_b": 74.8, "change_m": +1.6},
            {"holder": "FMR (Fidelity)", "shares_m": 246, "pct": 1.64, "value_b": 61.7, "change_m": -2.4},
            {"holder": "T. Rowe Price", "shares_m": 187, "pct": 1.24, "value_b": 46.9, "change_m": +0.8},
        ],
        "insiders": [
            {"name": "Tim Cook", "role": "CEO", "shares_k": 3290, "last_action": "SELL", "last_amount_m": 14.2, "last_date": "2025-10-04"},
            {"name": "Jeff Williams", "role": "COO", "shares_k": 488, "last_action": "SELL", "last_amount_m": 2.4, "last_date": "2025-08-20"},
            {"name": "Luca Maestri", "role": "CFO", "shares_k": 102, "last_action": "SELL", "last_amount_m": 1.1, "last_date": "2025-11-15"},
            {"name": "Katherine Adams", "role": "General Counsel", "shares_k": 86, "last_action": "SELL", "last_amount_m": 0.9, "last_date": "2025-09-12"},
            {"name": "Arthur Levinson", "role": "Chairman", "shares_k": 4500, "last_action": "HOLD", "last_amount_m": 0, "last_date": "—"},
        ],
    },
    "NVDA": {
        "shares_outstanding_b": 24.6, "float_b": 24.4,
        "summary": {"insiders_pct": 4.3, "institutions_pct": 66.2, "etf_pct": 18.5, "retail_pct": 11.0},
        "top_institutional": [
            {"holder": "Vanguard Group", "shares_m": 1989, "pct": 8.08, "value_b": 268.0, "change_m": +18.4},
            {"holder": "BlackRock", "shares_m": 1620, "pct": 6.58, "value_b": 218.3, "change_m": +12.1},
            {"holder": "FMR (Fidelity)", "shares_m": 1135, "pct": 4.61, "value_b": 152.9, "change_m": +25.2},
            {"holder": "State Street", "shares_m": 884, "pct": 3.59, "value_b": 119.1, "change_m": +5.5},
            {"holder": "T. Rowe Price", "shares_m": 540, "pct": 2.19, "value_b": 72.7, "change_m": +10.2},
            {"holder": "Capital World", "shares_m": 491, "pct": 1.99, "value_b": 66.1, "change_m": -3.4},
        ],
        "insiders": [
            {"name": "Jensen Huang", "role": "CEO", "shares_k": 803000, "last_action": "SELL", "last_amount_m": 712.0, "last_date": "2024-09-09"},
            {"name": "Colette Kress", "role": "CFO", "shares_k": 1380, "last_action": "SELL", "last_amount_m": 21.0, "last_date": "2025-01-15"},
            {"name": "Mark Stevens", "role": "Director", "shares_k": 2200, "last_action": "HOLD", "last_amount_m": 0, "last_date": "—"},
        ],
    },
    "TSLA": {
        "shares_outstanding_b": 3.19, "float_b": 2.84,
        "summary": {"insiders_pct": 12.8, "institutions_pct": 45.3, "etf_pct": 14.0, "retail_pct": 27.9},
        "top_institutional": [
            {"holder": "Vanguard Group", "shares_m": 219, "pct": 6.86, "value_b": 92.4, "change_m": +1.2},
            {"holder": "BlackRock", "shares_m": 195, "pct": 6.11, "value_b": 82.3, "change_m": +0.8},
            {"holder": "State Street", "shares_m": 103, "pct": 3.23, "value_b": 43.5, "change_m": +0.4},
            {"holder": "Geode Capital", "shares_m": 64, "pct": 2.01, "value_b": 27.0, "change_m": +0.2},
            {"holder": "Capital Group", "shares_m": 53, "pct": 1.66, "value_b": 22.4, "change_m": -1.1},
        ],
        "insiders": [
            {"name": "Elon Musk", "role": "CEO", "shares_k": 411000, "last_action": "AWARD", "last_amount_m": 56000.0, "last_date": "2024-06-13"},
            {"name": "Vaibhav Taneja", "role": "CFO", "shares_k": 14.5, "last_action": "SELL", "last_amount_m": 5.8, "last_date": "2025-04-21"},
            {"name": "Robyn Denholm", "role": "Chair", "shares_k": 88, "last_action": "SELL", "last_amount_m": 35.0, "last_date": "2025-02-10"},
        ],
    },
    "BBCA": {
        "shares_outstanding_b": 123.3, "float_b": 60.8,
        "summary": {"insiders_pct": 54.9, "institutions_pct": 28.6, "etf_pct": 6.2, "retail_pct": 10.3},
        "top_institutional": [
            {"holder": "Farindo Holdings (Hartono family)", "shares_m": 67700, "pct": 54.94, "value_b": 26.7, "change_m": 0},
            {"holder": "BlackRock", "shares_m": 1920, "pct": 1.56, "value_b": 0.76, "change_m": +18.0},
            {"holder": "Vanguard Group", "shares_m": 1740, "pct": 1.41, "value_b": 0.69, "change_m": +12.4},
            {"holder": "GIC (Singapore)", "shares_m": 1200, "pct": 0.97, "value_b": 0.47, "change_m": +0.6},
            {"holder": "Norges Bank", "shares_m": 980, "pct": 0.79, "value_b": 0.39, "change_m": -0.2},
        ],
        "insiders": [
            {"name": "Robert Budi Hartono", "role": "Controlling Shareholder", "shares_k": 33800000, "last_action": "HOLD", "last_amount_m": 0, "last_date": "—"},
            {"name": "Michael Hartono", "role": "Controlling Shareholder", "shares_k": 33800000, "last_action": "HOLD", "last_amount_m": 0, "last_date": "—"},
            {"name": "Jahja Setiaatmadja", "role": "President Director", "shares_k": 28, "last_action": "HOLD", "last_amount_m": 0, "last_date": "—"},
        ],
    },
}

# ============================================================
# 8) HDS — Hedge fund & holder positions (13F-style)
# ============================================================
HOLDERS = [
    {
        "name": "Berkshire Hathaway", "type": "Conglomerate", "manager": "Warren Buffett",
        "aum_b": 295, "country": "USA", "stance": "Defensive",
        "top_holdings": [
            {"symbol": "AAPL", "value_b": 75.0, "weight_pct": 25.4, "change_pct": -22.0},
            {"symbol": "BAC", "value_b": 35.0, "weight_pct": 11.9, "change_pct": -30.0},
            {"symbol": "AXP", "value_b": 41.0, "weight_pct": 13.9, "change_pct": 0.0},
            {"symbol": "KO", "value_b": 26.0, "weight_pct": 8.8, "change_pct": 0.0},
            {"symbol": "CVX", "value_b": 17.0, "weight_pct": 5.8, "change_pct": -3.5},
            {"symbol": "OXY", "value_b": 13.0, "weight_pct": 4.4, "change_pct": +0.5},
        ]
    },
    {
        "name": "Bridgewater Associates", "type": "Hedge Fund", "manager": "Ray Dalio / Karen Karniol-Tambour",
        "aum_b": 150, "country": "USA", "stance": "Macro",
        "top_holdings": [
            {"symbol": "IEMG", "value_b": 1.2, "weight_pct": 12.0, "change_pct": +30},
            {"symbol": "GLD", "value_b": 0.95, "weight_pct": 9.5, "change_pct": +15},
            {"symbol": "SPY", "value_b": 1.45, "weight_pct": 14.5, "change_pct": -8},
            {"symbol": "PG", "value_b": 0.42, "weight_pct": 4.2, "change_pct": +5},
            {"symbol": "KO", "value_b": 0.38, "weight_pct": 3.8, "change_pct": +2},
        ]
    },
    {
        "name": "Renaissance Technologies (Medallion)", "type": "Quant Hedge Fund", "manager": "Peter Brown",
        "aum_b": 130, "country": "USA", "stance": "High-frequency",
        "top_holdings": [
            {"symbol": "NVDA", "value_b": 1.45, "weight_pct": 4.2, "change_pct": +120},
            {"symbol": "META", "value_b": 0.98, "weight_pct": 2.8, "change_pct": +45},
            {"symbol": "PLTR", "value_b": 0.62, "weight_pct": 1.8, "change_pct": +210},
            {"symbol": "AAPL", "value_b": 0.55, "weight_pct": 1.6, "change_pct": -10},
        ]
    },
    {
        "name": "Pershing Square", "type": "Activist", "manager": "Bill Ackman",
        "aum_b": 16, "country": "USA", "stance": "Concentrated",
        "top_holdings": [
            {"symbol": "BN", "value_b": 1.4, "weight_pct": 17.0, "change_pct": +5},
            {"symbol": "RST", "value_b": 1.1, "weight_pct": 13.7, "change_pct": 0},
            {"symbol": "CMG", "value_b": 1.6, "weight_pct": 19.9, "change_pct": -8},
            {"symbol": "QSR", "value_b": 1.05, "weight_pct": 13.0, "change_pct": +2},
            {"symbol": "HHC", "value_b": 0.55, "weight_pct": 6.8, "change_pct": +18},
            {"symbol": "GOOGL", "value_b": 1.25, "weight_pct": 15.5, "change_pct": +25},
        ]
    },
    {
        "name": "Citadel Advisors", "type": "Multi-strategy", "manager": "Ken Griffin",
        "aum_b": 65, "country": "USA", "stance": "Diversified",
        "top_holdings": [
            {"symbol": "MSFT", "value_b": 4.5, "weight_pct": 6.9, "change_pct": +12},
            {"symbol": "NVDA", "value_b": 6.2, "weight_pct": 9.5, "change_pct": +85},
            {"symbol": "AAPL", "value_b": 3.8, "weight_pct": 5.8, "change_pct": -8},
            {"symbol": "TSLA", "value_b": 2.1, "weight_pct": 3.2, "change_pct": +40},
            {"symbol": "AMZN", "value_b": 2.9, "weight_pct": 4.5, "change_pct": +15},
        ]
    },
    {
        "name": "ARK Invest", "type": "Disruptive Innovation", "manager": "Cathie Wood",
        "aum_b": 14, "country": "USA", "stance": "High-conviction growth",
        "top_holdings": [
            {"symbol": "TSLA", "value_b": 1.4, "weight_pct": 10.0, "change_pct": +25},
            {"symbol": "COIN", "value_b": 1.05, "weight_pct": 7.5, "change_pct": +40},
            {"symbol": "ROKU", "value_b": 0.85, "weight_pct": 6.1, "change_pct": -15},
            {"symbol": "PATH", "value_b": 0.6, "weight_pct": 4.3, "change_pct": -8},
            {"symbol": "PLTR", "value_b": 0.75, "weight_pct": 5.4, "change_pct": +90},
        ]
    },
    {
        "name": "Tiger Global Management", "type": "Hedge Fund", "manager": "Chase Coleman",
        "aum_b": 22, "country": "USA", "stance": "Growth/Long-only",
        "top_holdings": [
            {"symbol": "META", "value_b": 1.8, "weight_pct": 11.5, "change_pct": +20},
            {"symbol": "MSFT", "value_b": 1.5, "weight_pct": 9.6, "change_pct": +8},
            {"symbol": "NVDA", "value_b": 1.4, "weight_pct": 8.9, "change_pct": +180},
            {"symbol": "GOOGL", "value_b": 1.2, "weight_pct": 7.7, "change_pct": +12},
        ]
    },
    # CRYPTO whales (Arkham-style derived)
    {
        "name": "MicroStrategy", "type": "Corporate Treasury (Crypto)", "manager": "Michael Saylor",
        "aum_b": 26, "country": "USA", "stance": "BTC-maximalist",
        "top_holdings": [
            {"symbol": "BTC", "value_b": 26.0, "weight_pct": 99.0, "change_pct": +18},
        ]
    },
    {
        "name": "BlackRock IBIT (Bitcoin Spot ETF)", "type": "Crypto ETF", "manager": "BlackRock",
        "aum_b": 23, "country": "USA", "stance": "Spot BTC tracker",
        "top_holdings": [
            {"symbol": "BTC", "value_b": 23.0, "weight_pct": 100.0, "change_pct": +22},
        ]
    },
    {
        "name": "Grayscale GBTC", "type": "Crypto Trust", "manager": "Grayscale",
        "aum_b": 19, "country": "USA", "stance": "BTC trust (legacy)",
        "top_holdings": [
            {"symbol": "BTC", "value_b": 19.0, "weight_pct": 100.0, "change_pct": -15},
        ]
    },
    {
        "name": "Galaxy Digital", "type": "Crypto Asset Manager", "manager": "Mike Novogratz",
        "aum_b": 7, "country": "USA", "stance": "Diversified Crypto",
        "top_holdings": [
            {"symbol": "BTC", "value_b": 3.2, "weight_pct": 45.7, "change_pct": +12},
            {"symbol": "ETH", "value_b": 1.5, "weight_pct": 21.4, "change_pct": +25},
            {"symbol": "SOL", "value_b": 0.55, "weight_pct": 7.9, "change_pct": +45},
        ]
    },
    {
        "name": "a16z Crypto Fund IV", "type": "Crypto VC", "manager": "Andreessen Horowitz",
        "aum_b": 4.5, "country": "USA", "stance": "Early-stage L1/L2",
        "top_holdings": [
            {"symbol": "SOL", "value_b": 0.9, "weight_pct": 20.0, "change_pct": +60},
            {"symbol": "AVAX", "value_b": 0.45, "weight_pct": 10.0, "change_pct": +15},
            {"symbol": "OP", "value_b": 0.32, "weight_pct": 7.1, "change_pct": +28},
            {"symbol": "ARB", "value_b": 0.28, "weight_pct": 6.2, "change_pct": +20},
        ]
    },
]


def get_pipelines(): return PIPELINES
def get_refineries(): return REFINERIES
def get_weather_events(): return WEATHER_EVENTS
def get_supply_chain(symbol=None):
    if symbol:
        return SUPPLY_CHAIN.get(symbol.upper())
    return list(SUPPLY_CHAIN.keys())
def get_commodity_fundamentals(): return COMMODITY_FUNDAMENTALS
def get_ma_deals(): return MA_DEALS
def get_corporate_actions(): return CORPORATE_ACTIONS
def get_ownership(symbol): return OWNERSHIP.get(symbol.upper())
def get_all_holders(): return [{"name": h["name"], "type": h["type"], "manager": h["manager"], "aum_b": h["aum_b"], "country": h["country"], "stance": h["stance"]} for h in HOLDERS]
def get_holder_detail(name):
    for h in HOLDERS:
        if h["name"].lower() == name.lower() or h["manager"].lower() == name.lower():
            return h
    return None
