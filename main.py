# main.py
import os
import sys

# Explicitly add the project root directory to Python's search path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import external module functions
from modules.company_search import search_menu
from modules.genetics import search_engine as run_genetics_lab
from modules.protein_lab.lab_menu import run_protein_lab


def education_center():
    """Interactive loop for the Education Center."""
    while True:
        print("\n========================================")
        print("           EDUCATION CENTER             ")
        print("========================================")
        print("1. Company Database (Integrated)")
        print("2. Disease Database (v0.6)")
        print("3. Drug Lookup (v0.6)")
        print("4. DNA & Biology Tools (Integrated)")
        print("5. Back to Main Menu")
        print("========================================")

        choice = input("\nSelect an option (1-5): ").strip()

        if choice == "1":
            search_menu()
        elif choice in {"2", "3"}:
            print("\n[Feature coming in upcoming releases]")
            input("Press Enter to continue...")
        elif choice == "4":
            # Connected to modules/genetics.py
            run_genetics_lab()
        elif choice == "5":
            break
        else:
            print(" Invalid choice. Please enter a number between 1 and 5.")


def investment_center():
    """Interactive loop for the Investment Center."""
    while True:
        print("\n========================================")
        print("          INVESTMENT CENTER             ")
        print("========================================")
        print("1. Stock Comparison Tool (v0.6)")
        print("2. P/E & Valuation Calculators (v0.6)")
        print("3. Portfolio Tracker (v0.8)")
        print("4. Back to Main Menu")
        print("========================================")

        choice = input("\nSelect an option (1-4): ").strip()

        if choice in {"1", "2", "3"}:
            print("\n[Feature coming in upcoming releases]")
            input("Press Enter to continue...")
        elif choice == "4":
            break
        else:
            print(" Invalid choice. Please enter a number between 1 and 4.")


def about_biovest():
    """Overview and mission statement for BioVest."""
    print("\n========================================")
    print("           ABOUT BIOVEST v0.5           ")
    print("========================================")
    print("BioVest is a modular biotech equity research")
    print("and molecular biology educational platform.")
    print("Built for the GSMST Senior Capstone project.")
    print("========================================")
    input("\nPress Enter to return...")


def main():
    """Main execution loop for BioVest."""
    while True:
        print("\n========================================")
        print("          WELCOME TO BIOVEST v0.5       ")
        print("========================================")
        print("1.  Education Center")
        print("2.  Investment Center")
        print("3.  Search Companies")
        print("4.  Protein & Nutrition Lab")
        print("5.  About BioVest")
        print("6.  Exit")
        print("========================================")

        choice = input("\nChoose an option (1-6): ").strip()

        if choice == "1":
            education_center()
        elif choice == "2":
            investment_center()
        elif choice == "3":
            search_menu()
        elif choice == "4":
            run_protein_lab()
        elif choice == "5":
            about_biovest()
        elif choice == "6":
            print("\nThank you for using BioVest! Exiting application...")
            sys.exit()
        else:
            print(" Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()