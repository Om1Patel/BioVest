# modules/company_search.py
import webbrowser
from database.companies import COMPANIES
from modules.utils import format_currency

def find_companies(query: str) -> list[dict]:
    """Finds companies matching a query by ticker, exact key, or partial name."""
    query = query.strip().lower()
    matches = []

    for key, info in COMPANIES.items():
        # Match ticker OR match partial name in key/full name
        if query == info["ticker"].lower() or query in key or query in info["name"].lower():
            matches.append(info)
            
    return matches

def display_company_profile(company: dict):
    """Prints a beautifully formatted profile for a selected company."""
    print("\n" + "=" * 50)
    print(f" PROFILE: {company['name'].upper()} ({company['ticker']})")
    print("=" * 50)
    print(f"Company ID:   #{company['id']}")
    print(f"Description:  {company['description']}")
    print(f"Industry:     {company['industry']}")
    print(f"Market Cap:   {format_currency(company['market_cap'])}")
    print(f"Employees:    {company['employees']:,}")
    print(f"Headquarters: {company['headquarters']}")
    print(f"Founded:      {company['founded']}")
    print(f"CEO:          {company['ceo']}")
    print(f"Key Products: {', '.join(company['products'])}")
    print(f"Website:      {company['website']}")
    print("=" * 50)

def search_menu():
    """Main execution engine for the Company Search module."""
    print("\n--- BIOVEST COMPANY SEARCH ENGINE ---")
    print("Available Tickers:", ", ".join([c["ticker"] for c in COMPANIES.values()]))

    while True:
        query = input("\nEnter company name or ticker (or type 'back'): ").strip()
        
        if query.lower() == 'back':
            break

        if not query:
            print("Please enter a valid search term.")
            continue

        results = find_companies(query)

        if not results:
            print(f"No companies found matching '{query}'. Try typing 'JNJ', 'Pfizer', or 'Lilly'.")
            continue

        # If multiple partial matches found (e.g., searching 'a')
        if len(results) > 1:
            print(f"\nFound {len(results)} matching companies:")
            for idx, c in enumerate(results, start=1):
                print(f"  {idx}. {c['name']} ({c['ticker']})")
            
            choice = input("\nSelect a number to view profile (or Enter to cancel): ").strip()
            if choice.isdigit() and 1 <= int(choice) <= len(results):
                selected_company = results[int(choice) - 1]
            else:
                continue
        else:
            selected_company = results[0]

        # Display profile
        display_company_profile(selected_company)

        # Post-display actions menu (Point #3 & Point #7 in ChatGPT's list!)
        while True:
            print("\nWhat would you like to do next?")
            print("1. Open Company Website in Browser")
            print("2. Search Another Company")
            print("3. Return to Main Menu")
            
            action = input("Select an option (1-3): ").strip()
            if action == '1':
                print(f"Launching {selected_company['website']} in your browser...")
                webbrowser.open(selected_company['website'])
            elif action == '2':
                break  # Breaks inner loop to perform another search
            elif action == '3':
                return  # Exits search module completely back to Main Menu
            else:
                print("Invalid choice. Please select 1, 2, or 3.")