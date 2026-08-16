# modules/protein_lab/amino_acids.py

def run_amino_acid_lab():
    """Interactive explorer for the 20 standard amino acids."""
    while True:
        print("\n=========================================")
        print("            AMINO ACID LAB               ")
        print("=========================================")
        print("1. Essential vs Non-Essential Overview")
        print("2. Search Specific Amino Acid (v0.6)")
        print("3. Compare Amino Acid Properties (v0.6)")
        print("4. Back to Protein Lab Menu")
        print("=========================================")

        choice = input("\nSelect option (1-4): ").strip()

        if choice == "1":
            print("\nEssential (9): Must come from diet (e.g., Leucine, Lysine, Valine).")
            print("Non-Essential (11): Synthesized by the body (e.g., Alanine, Glutamate).")
            input("\nPress ENTER to continue...")

        elif choice in {"2", "3"}:
            print("\n[Phase 2 Feature: Database search coming in v0.6]")
            input("\nPress ENTER to continue...")

        elif choice == "4":
            break
        else:
            print("\n[!] Invalid selection. Enter a number between 1 and 4.")