# modules/protein_lab/amino_acids.py

AMINO_ACIDS = {
    "ALANINE": {
        "code3": "Ala",
        "code1": "A",
        "type": "Non-polar (Hydrophobic)",
        "essential": False,
        "mw": 89.09,
        "role": "Key energy carrier in the glucose-alanine cycle between muscle and liver.",
    },
    "ARGININE": {
        "code3": "Arg",
        "code1": "R",
        "type": "Basic (+ Charged)",
        "essential": False,
        "mw": 174.20,
        "role": "Precursor for nitric oxide (NO) synthesis and urea cycle intermediate.",
    },
    "ASPARAGINE": {
        "code3": "Asn",
        "code1": "N",
        "type": "Polar (Uncharged)",
        "essential": False,
        "mw": 132.12,
        "role": "Common site for N-linked glycosylation in protein folding.",
    },
    "ASPARTIC ACID": {
        "code3": "Asp",
        "code1": "D",
        "type": "Acidic (- Charged)",
        "essential": False,
        "mw": 133.10,
        "role": "Acts as an excitatory neurotransmitter and active-site proton donor.",
    },
    "CYSTEINE": {
        "code3": "Cys",
        "code1": "C",
        "type": "Polar (Uncharged)",
        "essential": False,
        "mw": 121.16,
        "role": "Forms covalent disulfide bonds (-S-S-) that stabilize 3D tertiary protein structure.",
    },
    "GLUTAMIC ACID": {
        "code3": "Glu",
        "code1": "E",
        "type": "Acidic (- Charged)",
        "essential": False,
        "mw": 147.13,
        "role": "Primary excitatory neurotransmitter in the central nervous system.",
    },
    "GLUTAMINE": {
        "code3": "Gln",
        "code1": "Q",
        "type": "Polar (Uncharged)",
        "essential": False,
        "mw": 146.15,
        "role": "Most abundant free amino acid in blood; primary nitrogen donor for nucleotide synthesis.",
    },
    "GLYCINE": {
        "code3": "Gly",
        "code1": "G",
        "type": "Non-polar (Hydrophobic)",
        "essential": False,
        "mw": 75.07,
        "role": "Smallest amino acid; provides tight turn flexibility in collagen triple helices.",
    },
    "HISTIDINE": {
        "code3": "His",
        "code1": "H",
        "type": "Basic (+ Charged)",
        "essential": True,
        "mw": 155.16,
        "role": "Buffers physiological pH and coordinates iron in hemoglobin.",
    },
    "ISOLEUCINE": {
        "code3": "Ile",
        "code1": "I",
        "type": "Non-polar (Hydrophobic)",
        "essential": True,
        "mw": 131.17,
        "role": "Branched-chain amino acid (BCAA) critical for muscle metabolism and hemoglobin synthesis.",
    },
    "LEUCINE": {
        "code3": "Leu",
        "code1": "L",
        "type": "Non-polar (Hydrophobic)",
        "essential": True,
        "mw": 131.17,
        "role": "Primary BCAA trigger for mTOR signaling and muscle protein synthesis.",
    },
    "LYSINE": {
        "code3": "Lys",
        "code1": "K",
        "type": "Basic (+ Charged)",
        "essential": True,
        "mw": 146.19,
        "role": "Site of histone acetylation/methylation in epigenetic gene regulation.",
    },
    "METHIONINE": {
        "code3": "Met",
        "code1": "M",
        "type": "Non-polar (Hydrophobic)",
        "essential": True,
        "mw": 149.21,
        "role": "Encoded by the START codon (AUG); initiates nearly all eukaryotic protein translation.",
    },
    "PHENYLALANINE": {
        "code3": "Phe",
        "code1": "F",
        "type": "Non-polar (Aromatic)",
        "essential": True,
        "mw": 165.19,
        "role": "Precursor to tyrosine, dopamine, norepinephrine, and epinephrine.",
    },
    "PROLINE": {
        "code3": "Pro",
        "code1": "P",
        "type": "Non-polar (Hydrophobic)",
        "essential": False,
        "mw": 115.13,
        "role": "Rigid cyclic side chain that introduces structural kinks and breaks alpha-helices.",
    },
    "SERINE": {
        "code3": "Ser",
        "code1": "S",
        "type": "Polar (Uncharged)",
        "essential": False,
        "mw": 105.09,
        "role": "Primary target for kinase phosphorylation to switch enzymes ON/OFF.",
    },
    "THREONINE": {
        "code3": "Thr",
        "code1": "T",
        "type": "Polar (Uncharged)",
        "essential": True,
        "mw": 119.12,
        "role": "Supports immune antibody production and O-linked glycosylation.",
    },
    "TRYPTOPHAN": {
        "code3": "Trp",
        "code1": "W",
        "type": "Non-polar (Aromatic)",
        "essential": True,
        "mw": 204.23,
        "role": "Largest amino acid; biochemical precursor to serotonin and melatonin.",
    },
    "TYROSINE": {
        "code3": "Tyr",
        "code1": "Y",
        "type": "Polar (Aromatic)",
        "essential": False,
        "mw": 181.19,
        "role": "Target for Receptor Tyrosine Kinases (RTKs) in cancer and growth signaling.",
    },
    "VALINE": {
        "code3": "Val",
        "code1": "V",
        "type": "Non-polar (Hydrophobic)",
        "essential": True,
        "mw": 117.15,
        "role": "BCAA essential for tissue repair and nitrogen balance.",
    },
}


def _find_amino_acid(query: str) -> tuple[str, dict] | None:
    """Finds an amino acid by full name, 3-letter code, or 1-letter code."""
    q = query.strip().upper()
    for name, data in AMINO_ACIDS.items():
        if q == name or q == data["code3"].upper() or q == data["code1"].upper():
            return name, data
    return None


def run_amino_acid_lab():
    """Interactive explorer for the 20 standard amino acids."""
    while True:
        print("\n=========================================")
        print("            AMINO ACID LAB               ")
        print("=========================================")
        print("1. Essential vs Non-Essential Overview")
        print("2. Search Specific Amino Acid")
        print("3. Compare Amino Acid Properties")
        print("4. Back to Protein Lab Menu")
        print("=========================================")

        choice = input("\nSelect option (1-4): ").strip()

        if choice == "1":
            essential = [k.title() for k, v in AMINO_ACIDS.items() if v["essential"]]
            non_essential = [k.title() for k, v in AMINO_ACIDS.items() if not v["essential"]]
            print(f"\nEssential ({len(essential)}): {', '.join(essential)}")
            print(f"Non-Essential ({len(non_essential)}): {', '.join(non_essential)}")
            input("\nPress ENTER to continue...")

        elif choice == "2":
            query = input("\nEnter Amino Acid Name, 3-Letter, or 1-Letter Code (e.g., Leucine, Leu, L): ")
            result = _find_amino_acid(query)
            if not result:
                print(f"\n[!] '{query.strip()}' not found. Try 'Methionine', 'Cys', or 'W'.")
            else:
                name, data = result
                print("\n" + "=" * 52)
                print(f" {name} ({data['code3']} / {data['code1']})")
                print("=" * 52)
                print(f"Classification:   {data['type']}")
                print(f"Dietary Status:   {'Essential' if data['essential'] else 'Non-Essential'}")
                print(f"Molecular Weight: {data['mw']} g/mol")
                print(f"Biological Role:  {data['role']}")
                print("=" * 52)
            input("\nPress ENTER to continue...")

        elif choice == "3":
            q1 = input("\nEnter First Amino Acid (Name or Code): ")
            q2 = input("Enter Second Amino Acid (Name or Code): ")
            res1, res2 = _find_amino_acid(q1), _find_amino_acid(q2)

            if not res1 or not res2:
                print("\n[!] One or both amino acids were not found.")
            else:
                n1, d1 = res1
                n2, d2 = res2
                print("\n" + "=" * 68)
                print(f"{'PROPERTY':<18} | {n1:<22} | {n2:<22}")
                print("=" * 68)
                print(f"{'Codes (3 / 1)':<18} | {d1['code3'] + ' / ' + d1['code1']:<22} | {d2['code3'] + ' / ' + d2['code1']:<22}")
                print(f"{'Classification':<18} | {d1['type'][:22]:<22} | {d2['type'][:22]:<22}")
                print(f"{'Essential?':<18} | {str(d1['essential']):<22} | {str(d2['essential']):<22}")
                print(f"{'Mol. Weight':<18} | {str(d1['mw']) + ' g/mol':<22} | {str(d2['mw']) + ' g/mol':<22}")
                print("=" * 68)
            input("\nPress ENTER to continue...")

        elif choice == "4":
            break
        else:
            print("\n[!] Invalid selection. Enter a number between 1 and 4.")