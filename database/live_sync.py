"""
database/live_sync.py
Fetches live stock fundamentals from Yahoo Finance (yfinance) and active
Phase 1-3 clinical trials from the ClinicalTrials.gov API v2, backed by a
24-hour local JSON cache (data_cache.json) for fast loads and offline fallback.
"""

import json
import os
import time
import urllib.parse
import urllib.request
import yfinance as yf

CACHE_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data_cache.json")
CACHE_TTL_SECONDS = 24 * 60 * 60  # 24 hours


def _load_cache() -> dict:
    """Loads the local JSON cache if it exists and is valid JSON."""
    if not os.path.exists(CACHE_FILE):
        return {"stocks": {}, "trials": {}}
    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            data.setdefault("stocks", {})
            data.setdefault("trials", {})
            return data
    except (json.JSONDecodeError, OSError):
        return {"stocks": {}, "trials": {}}


def _save_cache(cache: dict) -> None:
    """Writes the updated cache dictionary to disk."""
    try:
        with open(CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(cache, f, indent=2)
    except OSError:
        pass


def _is_fresh(entry: dict) -> bool:
    """Returns True if the cached entry is less than 24 hours old."""
    if not entry or "timestamp" not in entry:
        return False
    return (time.time() - entry["timestamp"]) < CACHE_TTL_SECONDS


def _format_market_cap(raw_cap) -> str:
    """Formats raw dollar market cap into readable B / M / T strings."""
    if not raw_cap or not isinstance(raw_cap, (int, float)):
        return "N/A"
    if raw_cap >= 1_000_000_000_000:
        return f"${raw_cap / 1_000_000_000_000:.2f}T"
    if raw_cap >= 1_000_000_000:
        return f"${raw_cap / 1_000_000_000:.2f}B"
    if raw_cap >= 1_000_000:
        return f"${raw_cap / 1_000_000:.2f}M"
    return f"${raw_cap:,.0f}"


def get_live_stock_data(ticker: str, force_refresh: bool = False) -> dict:
    """
    Fetches live stock price, market cap, and trailing P/E ratio from Yahoo Finance.
    Uses a 24-hour local cache and falls back to stale cache if offline.
    """
    symbol = ticker.strip().upper()
    cache = _load_cache()
    cached_entry = cache["stocks"].get(symbol)

    if not force_refresh and cached_entry and _is_fresh(cached_entry):
        result = dict(cached_entry["data"])
        result["source"] = "Cache (<24h)"
        return result

    try:
        stock = yf.Ticker(symbol)
        info = stock.info or {}

        price = info.get("currentPrice") or info.get("regularMarketPrice")
        market_cap = info.get("marketCap")
        trailing_pe = info.get("trailingPE")

        if price is None:
            raise ValueError(f"No live price returned for {symbol}")

        live_data = {
            "ticker": symbol,
            "name": info.get("shortName") or symbol,
            "price": round(float(price), 2),
            "market_cap_raw": market_cap,
            "market_cap": _format_market_cap(market_cap),
            "pe_ratio": round(float(trailing_pe), 2) if trailing_pe else "N/A (Pre-Profit)",
            "52w_high": info.get("fiftyTwoWeekHigh", "N/A"),
            "52w_low": info.get("fiftyTwoWeekLow", "N/A"),
        }

        cache["stocks"][symbol] = {
            "timestamp": time.time(),
            "data": live_data,
        }
        _save_cache(cache)

        result = dict(live_data)
        result["source"] = "Yahoo Finance (Live)"
        return result 

    except Exception as e:
        if cached_entry and "data" in cached_entry:
            result = dict(cached_entry["data"])
            result["source"] = "Offline Fallback (Stale Cache)"
            return result
        return {
            "ticker": symbol,
            "name": symbol,
            "price": None,
            "market_cap_raw": None,
            "market_cap": "Unavailable",
            "pe_ratio": "Unavailable",
            "source": f"Offline / Error ({e})",
        }


def get_live_clinical_trials(sponsor_name: str, max_results: int = 5, force_refresh: bool = False) -> list:
    """
    Fetches recruiting/active Phase 1-3 clinical trials from ClinicalTrials.gov API v2
    for a given biotech/pharma sponsor name, backed by the 24-hour local cache.
    """
    key = sponsor_name.strip().lower()
    cache = _load_cache()
    cached_entry = cache["trials"].get(key)

    if not force_refresh and cached_entry and _is_fresh(cached_entry):
        return cached_entry["data"]

    try:
        query_params = urllib.parse.urlencode({
            "query.spons": sponsor_name,
            "filter.overallStatus": "RECRUITING,ACTIVE_NOT_RECRUITING",
            "pageSize": max_results,
            "format": "json",
        })
        url = f"https://clinicaltrials.gov/api/v2/studies?{query_params}"

        req = urllib.request.Request(url, headers={"User-Agent": "BioVest-Research-App/1.0"})
        with urllib.request.urlopen(req, timeout=8) as response:
            payload = json.loads(response.read().decode("utf-8"))

        studies = payload.get("studies", [])
        trials = []

        for study in studies:
            protocol = study.get("protocolSection", {})
            id_mod = protocol.get("identificationModule", {})
            status_mod = protocol.get("statusModule", {})
            design_mod = protocol.get("designModule", {})
            cond_mod = protocol.get("conditionsModule", {})

            phases = design_mod.get("phases", ["Not Applicable"])
            conditions = cond_mod.get("conditions", ["Unspecified"])

            trials.append({
                "nct_id": id_mod.get("nctId", "N/A"),
                "title": id_mod.get("briefTitle", "Untitled Study"),
                "status": status_mod.get("overallStatus", "Unknown"),
                "phase": ", ".join(phases),
                "conditions": ", ".join(conditions[:3]),
            })

        cache["trials"][key] = {
            "timestamp": time.time(),
            "data": trials,
        }
        _save_cache(cache)
        return trials

    except Exception:
        if cached_entry and "data" in cached_entry:
            return cached_entry["data"]
        return []


if __name__ == "__main__":
    print("Testing Yahoo Finance sync for CRSP...")
    print(get_live_stock_data("CRSP"))

    print("\nTesting ClinicalTrials.gov API v2 sync for Vertex Pharmaceuticals...")
    for t in get_live_clinical_trials("Vertex Pharmaceuticals", max_results=3):
        print(f" - [{t['nct_id']}] ({t['phase']}) {t['title']}") 