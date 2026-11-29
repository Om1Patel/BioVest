# modules/protein_lab/lab_menu.py

from modules.protein_lab.calculator import run_calculator_reference
from modules.protein_lab.protein_education import run_protein_basics
from modules.protein_lab.amino_acids import run_amino_acid_lab
from modules.genetics import run_simulator
from modules.protein_lab.foods import run_food_database
from modules.protein_lab.connections import run_biovest_connections


def run_protein_lab():
    """Main router loop for the BioVest Protein & Biology Lab."""
    while True:
        print("\n=========================================")
        print("     BIOVEST: PROTEIN & BIOLOGY LAB      ")
        print("=========================================")
        print("1. 🧮 Protein Reference & Science")
        print("2. 🧬 Protein Structure & Basics")
        print("3. 🧪 Amino Acid Lab")
        print("4. 🧬 DNA → RNA → Protein Simulator")
        print("5. 🍳 Food & Nutritional Science")
        print("6. 🔗 BioVest Connections (Gene → Company)")
        print("7. 🚪 Back to Main Menu")
        print("=========================================")

        choice = input("\nSelect option (1-7): ").strip()

        if choice == "1":
            run_calculator_reference()
        elif choice == "2":
            run_protein_basics()
        elif choice == "3":
            run_amino_acid_lab()
        elif choice == "4":
            run_simulator()
            input("\nPress ENTER to return...")
        elif choice == "5":
            run_food_database()
        elif choice == "6":
            run_biovest_connections()
        elif choice == "7":
            print("\nReturning to BioVest Main Menu...")
            break
        else:
            print("\n[!] Invalid selection. Enter a number between 1 and 7.")