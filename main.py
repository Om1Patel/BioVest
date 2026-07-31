# main.py
import sys
import os

# Explicitly add the project root directory to Python's search path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Now import the search_menu function directly
from modules.company_search import search_menu

def education_center():
    print("\n========================================")
    print("           EDUCATION CENTER             ")
    print("========================================")
    print("1. Company Database (Integrated)")
    print("2. Disease Database (v0.6)")
    print("3. Drug Lookup (v0.6)")
    print("4. DNA & Protein Tools (v0.7)")
    print("5. Back to Main Menu")
    print("========================================")
    input("Press Enter to return...")

def investment_center():
    print("\n========================================")
    print("          INVESTMENT CENTER             ")
    print("========================================")
    print("1. Stock Comparison Tool (v0.6)")
    print("2. P/E & Valuation Calculators (v0.6)")
    print("3. Portfolio Tracker (v0.8)")
    print("4. Back to Main Menu")
    print("========================================")
    input("Press Enter to return...")

def about_biovest():
    print("\n========================================")
    print("           ABOUT BIOVEST v0.5           ")
    print("========================================")
    print("BioVest is a modular biotech equity research")
    print("and molecular biology educational platform.")
    print("Built for the GSMST Senior Capstone project.")
    print("========================================")
    input("Press Enter to return...")

def main():
    while True:
        print("\n========================================")
        print("          WELCOME TO BIOVEST v0.5       ")
        print("========================================")
        print("1.  Education Center")
        print("2.  Investment Center")
        print("3.  Search Companies")
        print("4.  Protein Calculator")
        print("5.  About BioVest")
        print("6.  Exit")
        print("========================================")

        choice = input("Choose an option (1-6): ").strip()

        if choice == '1':
            education_center()
        elif choice == '2':
            investment_center()
        elif choice == '3':
           search_menu()
        elif choice == '4':
            print("\n[Protein Calculator scheduled for Version 0.7]")
            input("Press Enter to return...")
        elif choice == '5':
            about_biovest()
        elif choice == '6':
            print("\nThank you for using BioVest! Exiting application...")
            sys.exit()
        else:
            print(" Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()