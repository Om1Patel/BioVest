"""
modules/drug_disease_lookup.py
Interactive menu allowing users to search therapies by drug name, search by disease/condition, 
or list all tracked pipelines from database/pipelines.py.
"""

try:
    from .database.pipelines import DRUGS, DISEASES  # pyright: ignore[reportMissingImports]
except ImportError:
    try:
        from modules.database.pipelines import DRUGS, DISEASES  # pyright: ignore[reportMissingImports]
    except ImportError:
        from database.pipelines import DRUGS, DISEASES  # pyright: ignore[reportMissingImports]

try:
    from .utils import clear_screen, print_banner, get_validated_choice
except ImportError:
    from modules.utils import clear_screen, print_banner, get_validated_choice

def search_by_drug():
    clear_screen()
    print_banner("Search Pipeline Therapy by Drug Name")
    query = input("Enter drug name keyword (e.g., Tirzepatide, Exa-cel): ").strip().lower()
    
    matches = {name: data for name, data in DRUGS.items() if query in name.lower() or query in data["company"].lower()}
    
    if not matches:
        print(f"\nNo pipeline therapies found matching '{query}'.")
    else:
        print(f"\nFound {len(matches)} matching therapy/ies:\n")
        for drug_name, info in matches.items():
            print(f"• Drug Name : {drug_name}")
            print(f"  Company   : {info['company']} ({info['ticker']})")
            print(f"  Phase     : {info['phase']}")
            print(f"  Mechanism : {info['mechanism']}")
            print(f"  Target    : {info['target']}")
            print(f"  Indication: {info['indication']}")
            print("-" * 50)
    input("\nPress Enter to return to the lookup menu...")

def search_by_disease():
    clear_screen()
    print_banner("Search Pipeline Therapy by Disease / Indication")
    
    print("Tracked Diseases:")
    for dis in DISEASES.keys():
        print(f"  - {dis}")
    print("-" * 50)
    
    query = input("Enter disease or condition keyword: ").strip().lower()
    matched_diseases = {dis: data for dis, data in DISEASES.items() if query in dis.lower() or query in data["mechanism"].lower()}
    
    if not matched_diseases:
        print(f"\nNo conditions found matching '{query}'.")
    else:
        for dis_name, dis_info in matched_diseases.items():
            print(f"\nCondition : {dis_name}")
            print(f"Genetic Cause : {dis_info['genetic_cause']}")
            print(f"Mechanism     : {dis_info['mechanism']}")
            print("Linked Therapies:")
            if dis_info["linked_drugs"]:
                for d in dis_info["linked_drugs"]:
                    d_info = DRUGS.get(d, {})
                    print(f"  -> {d} [{d_info.get('ticker', 'N/A')}] - Phase: {d_info.get('phase', 'N/A')}")
            else:
                print("  -> None currently tracked in active pipeline database.")
            print("-" * 50)
    input("\nPress Enter to return to the lookup menu...")

def list_all_pipelines():
    clear_screen()
    print_banner("All Tracked Pipeline Therapies & Indications")
    
    print(f"{'Drug Name':<35} | {'Ticker':<6} | {'Phase':<20} | {'Indication'}")
    print("-" * 90)
    for drug_name, info in DRUGS.items():
        print(f"{drug_name:<35} | {info['ticker']:<6} | {info['phase']:<20} | {info['indication']}")
    
    print("-" * 90)
    input("\nPress Enter to return to the lookup menu...")

def run_drug_disease_lookup():
    """Main entry point for the Drug & Disease Pipeline Lookup subsystem."""
    while True:
        clear_screen()
        print_banner("BioFin & Biotech Pipeline Lookup Center", "Explore clinical pipelines, mechanisms, and therapeutic indications")
        print("1. Search by Drug Name / Company")
        print("2. Search by Disease / Condition")
        print("3. List All Tracked Pipelines")
        print("4. Return to Main Menu")
        
        choice = get_validated_choice("\nEnter your choice (1-4): ", 1, 4)
        
        if choice == 1:
            search_by_drug()
        elif choice == 2:
            search_by_disease()
        elif choice == 3:
            list_all_pipelines()
        elif choice == 4:
            break