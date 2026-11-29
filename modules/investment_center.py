"""
modules/investment_center.py
Financial analysis suite for BioVest: live stock comparison, biotech valuation &
cash runway calculators, and a persistent JSON portfolio/watchlist tracker.
"""

import json
import os
from database.companies import COMPANIES
from database.live_sync import get_live_stock_data

WATCHLIST_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "watchlist.json")


def _load_watchlist() -> list:
    """Loads saved portfolio holdings from watchlist.json."""
    if not os.path.exists(WATCHLIST_FILE):
        return []
    try:
        with open(WATCHLIST_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def _save_watchlist(holdings: list) -> None:
    """Saves portfolio holdings to watchlist.json."""
    try:
        with open(WATCHLIST_FILE, "w", encoding="utf-8") as f:
            json.dump(holdings, f, indent=2)
    except OSError:
        pass


def _get_float(prompt: str, allow_zero: bool = False):
    """Safely parses a non-negative float from user input."""
    raw = input(prompt).strip()
    try:
        val = float(raw)
        if val < 0 or (not allow_zero and val == 0):
            print("  [!] Please enter a positive number.")
            return None
        return val
    except ValueError:
        print("  [!] Invalid numeric input.")
        return None


def compare_stocks() -> None:
    """Fetches and compares 2 to 4 biotech tickers side-by-side using live_sync."""
    print("\n--- LIVE BIOTECH STOCK COMPARISON ---")
    available = ", ".join(COMPANIES.keys()) if COMPANIES else "CRSP, VRTX, LLY, MRNA, ABBV, GILD, AZN"
    print(f"Tracked Tickers: {available}")
    raw = input("Enter 2 to 4 tickers separated by commas (e.g., CRSP, VRTX, LLY): ").strip()
    tickers = [t.strip().upper() for t in raw.split(",") if t.strip()][:4]

    if len(tickers) < 2:
        print("  [!] Enter at least two tickers to compare.")
        return

    print("\nFetching live market data...\n")
    rows = [get_live_stock_data(t) for t in tickers]

    header = f"{'Ticker':<8} | {'Company':<24} | {'Price':<10} | {'Market Cap':<12} | {'P/E Ratio':<16} | {'Source'}"
    print(header)
    print("-" * len(header))
    for r in rows:
        price_str = f"${r['price']:,.2f}" if r.get("price") is not None else "N/A"
        name_str = str(r.get("name", r["ticker"]))[:23]
        print(
            f"{r['ticker']:<8} | {name_str:<24} | {price_str:<10} | "
            f"{str(r.get('market_cap', 'N/A')):<12} | {str(r.get('pe_ratio', 'N/A')):<16} | {r.get('source', '')}"
        )


def valuation_calculators() -> None:
    """Provides Biotech Cash Runway and Price-to-Earnings (P/E) calculators."""
    print("\n--- BIOTECH VALUATION & RUNWAY CALCULATORS ---")
    print("1. Cash Runway Calculator (Months of Cash Remaining)")
    print("2. Price-to-Earnings (P/E) Ratio Calculator")
    choice = input("Select calculator (1-2): ").strip()

    if choice == "1":
        cash = _get_float("Total Cash & Equivalents ($ Millions): ")
        if cash is None:
            return
        burn = _get_float("Quarterly Net Cash Burn ($ Millions): ")
        if burn is None:
            return
        quarters = cash / burn
        months = quarters * 3
        print(f"\n  Estimated Cash Runway: {months:.1f} months ({quarters:.1f} quarters)")
        if months < 12:
            print("  Risk Flag: High dilution risk (<12 months runway — near-term financing likely).")
        elif months < 24:
            print("  Risk Flag: Moderate runway (12-24 months — monitor clinical trial readouts).")
        else:
            print("  Risk Flag: Strong balance sheet (>24 months runway).")

    elif choice == "2":
        price = _get_float("Current Share Price ($): ")
        if price is None:
            return
        eps = _get_float("Trailing 12-Month Earnings Per Share / EPS ($): ", allow_zero=True)
        if eps is None:
            return
        if eps == 0:
            print("\n  P/E Ratio: N/A (Pre-profit / zero earnings — value using cash runway & pipeline phase).")
        else:
            print(f"\n  Calculated P/E Ratio: {price / eps:.2f}x")
    else:
        print("  [!] Invalid selection.")


def portfolio_tracker() -> None:
    """Manages persistent stock holdings in watchlist.json with live P/L valuation."""
    while True:
        holdings = _load_watchlist()
        print("\n--- BIOVEST PORTFOLIO & WATCHLIST TRACKER ---")
        if not holdings:
            print("Your portfolio is currently empty.")
        else:
            total_cost = 0.0
            total_value = 0.0
            header = f"{'#':<3} | {'Ticker':<7} | {'Shares':<8} | {'Avg Cost':<10} | {'Live Price':<10} | {'Gain/Loss'}"
            print(header)
            print("-" * len(header))
            for idx, item in enumerate(holdings, start=1):
                ticker = item["ticker"]
                shares = float(item["shares"])
                avg_cost = float(item["avg_cost"])
                live = get_live_stock_data(ticker)
                live_price = live.get("price")

                cost_basis = shares * avg_cost
                total_cost += cost_basis

                if live_price is not None:
                    mkt_val = shares * live_price
                    total_value += mkt_val
                    diff = mkt_val - cost_basis
                    pct = (diff / cost_basis * 100) if cost_basis > 0 else 0.0
                    gl_str = f"${diff:+,.2f} ({pct:+.1f}%)"
                    lp_str = f"${live_price:,.2f}"
                else:
                    total_value += cost_basis
                    gl_str = "Offline"
                    lp_str = "N/A"

                print(f"{idx:<3} | {ticker:<7} | {shares:<8.2f} | ${avg_cost:<9.2f} | {lp_str:<10} | {gl_str}")

            net_diff = total_value - total_cost
            net_pct = (net_diff / total_cost * 100) if total_cost > 0 else 0.0
            print("-" * len(header))
            print(f"Total Cost Basis: ${total_cost:,.2f}  |  Live Value: ${total_value:,.2f}  |  Net P/L: ${net_diff:+,.2f} ({net_pct:+.1f}%)")

        print("\n1. Add / Update Position")
        print("2. Remove Position")
        print("3. Back to Investment Center")
        sub = input("Select option (1-3): ").strip()

        if sub == "1":
            ticker = input("Ticker Symbol (e.g., CRSP): ").strip().upper()
            if not ticker:
                continue
            shares = _get_float("Number of Shares: ")
            if shares is None:
                continue
            avg_cost = _get_float("Average Purchase Price per Share ($): ")
            if avg_cost is None:
                continue

            updated = False
            for h in holdings:
                if h["ticker"] == ticker:
                    h["shares"] = shares
                    h["avg_cost"] = avg_cost
                    updated = True
                    break
            if not updated:
                holdings.append({"ticker": ticker, "shares": shares, "avg_cost": avg_cost})
            _save_watchlist(holdings)
            print(f"  Saved {shares} shares of {ticker} to watchlist.json.")

        elif sub == "2":
            if not holdings:
                continue
            ticker = input("Enter ticker to remove: ").strip().upper()
            new_holdings = [h for h in holdings if h["ticker"] != ticker]
            if len(new_holdings) == len(holdings):
                print(f"  [!] {ticker} not found in portfolio.")
            else:
                _save_watchlist(new_holdings)
                print(f"  Removed {ticker}.")

        elif sub == "3":
            break
        else:
            print("  [!] Invalid option.")


def run_investment_center() -> None:
    """Main entry point for the BioVest Investment Center module."""
    while True:
        print("\n==========================================")
        print("       BIOVEST INVESTMENT CENTER")
        print("==========================================")
        print("1. Live Stock Comparison (Yahoo Finance)")
        print("2. Valuation & Cash Runway Calculators")
        print("3. Portfolio & Watchlist Tracker")
        print("4. Return to Main Menu")
        choice = input("\nSelect an option (1-4): ").strip()

        if choice == "1":
            compare_stocks()
        elif choice == "2":
            valuation_calculators()
        elif choice == "3":
            portfolio_tracker()
        elif choice == "4":
            break
        else:
            print("  [!] Please enter a number from 1 to 4.")