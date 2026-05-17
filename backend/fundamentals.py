"""Fetch latest financial fundamentals from Yahoo quoteSummary endpoint."""
import requests
import time
import threading
from concurrent.futures import ThreadPoolExecutor

UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"

_cache = {}
_lock = threading.RLock()
TTL = 3600  # 1h — fundamentals don't change intraday


def _fetch_yahoo_fundamentals(yh_sym):
    """Return latest financial stats from Yahoo quoteSummary."""
    try:
        modules = "summaryDetail,defaultKeyStatistics,financialData,incomeStatementHistory,balanceSheetHistory,cashflowStatementHistory,assetProfile,majorHoldersBreakdown,institutionOwnership"
        r = requests.get(
            f"https://query1.finance.yahoo.com/v10/finance/quoteSummary/{yh_sym}",
            params={"modules": modules},
            headers={"User-Agent": UA, "Accept": "application/json"},
            timeout=10,
        )
        if r.status_code != 200:
            return None
        j = r.json()
        result = (j.get("quoteSummary", {}).get("result") or [None])[0]
        if not result:
            return None
        return result
    except Exception:
        return None


def _safe(val):
    if isinstance(val, dict):
        return val.get("raw")
    return val


def parse_fundamentals(raw, symbol):
    """Parse Yahoo result into our company shape."""
    if not raw:
        return None
    sd = raw.get("summaryDetail", {}) or {}
    ks = raw.get("defaultKeyStatistics", {}) or {}
    fd = raw.get("financialData", {}) or {}
    ap = raw.get("assetProfile", {}) or {}
    out = {
        "symbol": symbol,
        "ceo": (ap.get("companyOfficers") or [{}])[0].get("name") if ap.get("companyOfficers") else None,
        "employees": _safe(ap.get("fullTimeEmployees")),
        "headquarters": f"{ap.get('city','')}, {ap.get('country','')}",
        "website": ap.get("website"),
        "description": ap.get("longBusinessSummary"),
        "sector": ap.get("sector"),
        "industry": ap.get("industry"),
        "pe": _safe(sd.get("trailingPE") or ks.get("forwardPE")),
        "eps": _safe(ks.get("trailingEps")),
        "dividend_yield": _safe(sd.get("dividendYield")),
        "beta": _safe(ks.get("beta")),
        "market_cap": _safe(sd.get("marketCap")),
        "52w_high": _safe(sd.get("fiftyTwoWeekHigh")),
        "52w_low": _safe(sd.get("fiftyTwoWeekLow")),
        "profit_margin": _safe(fd.get("profitMargins")),
        "operating_margin": _safe(fd.get("operatingMargins")),
        "revenue_growth": _safe(fd.get("revenueGrowth")),
        "earnings_growth": _safe(fd.get("earningsGrowth")),
        "total_cash": _safe(fd.get("totalCash")),
        "total_debt": _safe(fd.get("totalDebt")),
        "free_cashflow": _safe(fd.get("freeCashflow")),
        "operating_cashflow": _safe(fd.get("operatingCashflow")),
        "revenue_ttm": _safe(fd.get("totalRevenue")),
        "gross_profit_ttm": _safe(fd.get("grossProfits")),
        "ebitda": _safe(fd.get("ebitda")),
        "return_on_equity": _safe(fd.get("returnOnEquity")),
        "return_on_assets": _safe(fd.get("returnOnAssets")),
        "current_ratio": _safe(fd.get("currentRatio")),
        "debt_to_equity": _safe(fd.get("debtToEquity")),
        "recommendation": fd.get("recommendationKey"),
        "target_mean_price": _safe(fd.get("targetMeanPrice")),
        "num_analysts": _safe(fd.get("numberOfAnalystOpinions")),
    }
    # Financial statements (last 4 years)
    inc_hist = (raw.get("incomeStatementHistory") or {}).get("incomeStatementHistory", [])
    out["income_statement"] = [{
        "period": (i.get("endDate") or {}).get("fmt", "")[:4],
        "revenue": _safe(i.get("totalRevenue")),
        "gross_profit": _safe(i.get("grossProfit")),
        "operating_income": _safe(i.get("operatingIncome")),
        "net_income": _safe(i.get("netIncome")),
        "ebit": _safe(i.get("ebit")),
    } for i in inc_hist[:4]]

    bs_hist = (raw.get("balanceSheetHistory") or {}).get("balanceSheetStatements", [])
    out["balance_sheet"] = [{
        "period": (b.get("endDate") or {}).get("fmt", "")[:4],
        "total_assets": _safe(b.get("totalAssets")),
        "total_liabilities": _safe(b.get("totalLiab")),
        "total_equity": _safe(b.get("totalStockholderEquity")),
        "cash": _safe(b.get("cash")),
        "debt": _safe(b.get("longTermDebt")),
    } for b in bs_hist[:4]]

    cf_hist = (raw.get("cashflowStatementHistory") or {}).get("cashflowStatements", [])
    out["cash_flow"] = [{
        "period": (c.get("endDate") or {}).get("fmt", "")[:4],
        "operating_cf": _safe(c.get("totalCashFromOperatingActivities")),
        "investing_cf": _safe(c.get("totalCashflowsFromInvestingActivities")),
        "financing_cf": _safe(c.get("totalCashFromFinancingActivities")),
        "capex": _safe(c.get("capitalExpenditures")),
    } for c in cf_hist[:4]]

    # Major holders
    mh = raw.get("majorHoldersBreakdown", {}) or {}
    out["holders_summary"] = {
        "insiders_pct": _safe(mh.get("insidersPercentHeld")),
        "institutions_pct": _safe(mh.get("institutionsPercentHeld")),
        "institutions_count": _safe(mh.get("institutionsCount")),
    }
    inst = (raw.get("institutionOwnership") or {}).get("ownershipList", [])
    out["top_institutional_holders"] = [{
        "name": h.get("organization"),
        "shares": _safe(h.get("position")),
        "value": _safe(h.get("value")),
        "pct_held": _safe(h.get("pctHeld")),
        "report_date": (h.get("reportDate") or {}).get("fmt"),
    } for h in inst[:15]]

    return out


def fundamentals(yh_sym, internal_sym):
    """Get cached or freshly fetched fundamentals."""
    with _lock:
        c = _cache.get(yh_sym)
        if c and (time.time() - c["ts"]) < TTL:
            return c["data"]
    raw = _fetch_yahoo_fundamentals(yh_sym)
    parsed = parse_fundamentals(raw, internal_sym) if raw else None
    if parsed:
        with _lock:
            _cache[yh_sym] = {"ts": time.time(), "data": parsed}
    return parsed
