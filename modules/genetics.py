import sys

# Knowledge Database mapping keywords/topics to deep-dive biological information
BIOLOGY_DATABASE = {
    "PROTEIN": """
=================================================================
TOPIC: PROTEINS & FUNCTION
=================================================================
What is a Protein?
Proteins are large biomolecules consisting of one or more long chains 
of amino acid residues. They perform almost all cellular functions.

Key Functions in Biology:
• Enzymes: Biological catalysts that speed up chemical reactions (e.g., Lactase, DNA Polymerase).
• Structure: Fibrous proteins provide support (e.g., Collagen in skin/bone, Keratin in hair).
• Transport: Move molecules across membranes or throughout organisms (e.g., Hemoglobin carrying O2).
• Cell Signaling: Receptor proteins and hormones coordinate responses (e.g., Insulin).
• Defense: Immunoglobulins (antibodies) recognize and bind to foreign antigens.
""",

    "AMINO ACID": """
=================================================================
TOPIC: AMINO ACIDS & PEPTIDE BONDS
=================================================================
Amino Acid Structure:
Every amino acid features a central Alpha-Carbon bound to four components:
  1. Amino Group (-NH2)
  2. Carboxyl Group (-COOH)
  3. Hydrogen Atom (-H)
  4. R-Group / Side Chain (Determines chemical behavior)

The 20 Standard Amino Acids:
• Non-polar / Hydrophobic: Alanine, Valine, Leucine, Isoleucine, Proline, Phenylalanine, Methionine, Tryptophan.
• Polar / Uncharged: Glycine, Serine, Threonine, Cysteine, Tyrosine, Asparagine, Glutamine.
• Acidic (Negatively Charged): Aspartic acid, Glutamic acid.
• Basic (Positively Charged): Lysine, Arginine, Histidine.

Peptide Bond Formation:
Amino acids link together via Dehydration Synthesis (condensation reaction), where the 
carboxyl group of one reacts with the amino group of another, releasing H2O to form a C-N peptide bond.
""",

    "DNA": """
=================================================================
TOPIC: DNA (DEOXYRIBONUCLEIC ACID)
=================================================================
Structure & Properties:
• Double Helix: Two antiparallel strands running 5' to 3' and 3' to 5'.
• Sugar-Phosphate Backbone: Deoxyribose sugar + phosphate groups linked by phosphodiester bonds.
• Nitrogenous Bases: Adenine (A), Thymine (T), Cytosine (C), Guanine (G).

Base Pairing Rules (Chargaff's Rule):
• Adenine (A) pairs with Thymine (T) via 2 Hydrogen Bonds.
• Cytosine (C) pairs with Guanine (G) via 3 Hydrogen Bonds (higher thermal stability).
""",

    "RNA": """
=================================================================
TOPIC: RNA (RIBONUCLEIC ACID)
=================================================================
Key Differences from DNA:
1. Sugar: Contains Ribose (has a 2'-OH group, making it more reactive/less stable than DNA).
2. Strands: Single-stranded, though it can fold into complex 3D shapes.
3. Bases: Uses Uracil (U) instead of Thymine (T). (A pairs with U).

Major Types of RNA:
• mRNA (Messenger RNA): Carries genetic recipes from DNA in nucleus to the ribosome.
• tRNA (Transfer RNA): Adapter molecule carrying specific amino acids to matching mRNA codons.
• rRNA (Ribosomal RNA): Catalytic core of the ribosome (acts as a ribozyme).
• snRNA (Small Nuclear RNA): Forms spliceosomes to cut out introns during pre-mRNA processing.
""",

    "TRANSCRIPTION": """
=================================================================
TOPIC: TRANSCRIPTION (DNA -> PRE-mRNA)
=================================================================
Occurs in the Nucleus (in Eukaryotes):

1. Initiation: RNA Polymerase binds to a promoter region (e.g., TATA box) assisted by transcription factors.
2. Elongation: RNA Polymerase unwinds DNA and reads the template strand 3' to 5', synthesizing a complementary pre-mRNA 5' to 3'.
   • DNA 'A' -> RNA 'U'
   • DNA 'T' -> RNA 'A'
   • DNA 'C' -> RNA 'G'
   • DNA 'G' -> RNA 'C'
3. Termination: Reaches a terminator sequence; RNA Polymerase detaches.

Post-Transcriptional Modifications (Eukaryotes):
• 5' Cap: Modified Guanine added to 5' end for stability and ribosome recognition.
• Poly-A Tail: Polyadenylation at 3' end (~200 Adenines) prevents degradation.
• Splicing: Introns (non-coding) are removed by spliceosomes; Exons (coding) are joined together.
""",

    "TRANSLATION": """
=================================================================
TOPIC: TRANSLATION (mRNA -> PROTEIN)
=================================================================
Occurs in the Cytoplasm / Ribosome:

1. Initiation: Small ribosomal subunit binds mRNA at the 5' cap and scans for Start Codon (AUG). Initiator tRNA (Met) binds. Large subunit joins.
2. Elongation:
   • A Site (Aminoacyl): Incoming tRNA with matching anticodon enters.
   • P Site (Peptidyl): Ribosome catalyzes peptide bond between amino acids.
   • E Site (Exit): Unloaded tRNA exits as ribosome shifts down 1 codon (3 bases).
3. Termination: Ribosome encounters Stop Codon (UAA, UAG, UGA). Release factors trigger release of completed polypeptide chain.
""",

    "FOLDING": """
=================================================================
TOPIC: PROTEIN FOLDING & STRUCTURE
=================================================================
The 4 Levels of Protein Hierarchy:

1. Primary (1°) Structure:
   • The linear chain sequence of amino acids linked by covalent peptide bonds.
2. Secondary (2°) Structure:
   • Local backbone interactions stabilized by hydrogen bonds:
     - Alpha-Helices (coiled structures)
     - Beta-Pleated Sheets (parallel or antiparallel strands)
3. Tertiary (3°) Structure:
   • Overall 3D shape formed by R-group interactions (Hydrophobic packing, Ionic bonds, Disulfide bridges between Cysteine residues).
4. Quaternary (4°) Structure:
   • Multi-subunit complex consisting of more than one folded polypeptide chain (e.g., Hemoglobin).
""",

    "MUTATION": """
=================================================================
TOPIC: GENETIC MUTATIONS
=================================================================
Types of DNA Mutations:

Point Mutations (Single base pair change):
• Silent: Codon changes, but codes for the SAME amino acid (degeneracy of genetic code).
• Missense: Codon changes to code for a DIFFERENT amino acid (e.g., Sickle Cell Anemia).
• Nonsense: Codon changes to a STOP codon, producing a truncated/non-functional protein.

Frameshift Mutations:
• Insertion or Deletion of 1 or 2 nucleotides shifts the downstream reading frame completely, altering every codon following the mutation.
""",

    "ENZYMES": """
=================================================================
TOPIC: ENZYMES & REACTION KINETICS
=================================================================
What Are Enzymes?
Enzymes are biological catalysts (mostly proteins) that speed up chemical reactions
by lowering the Activation Energy (Ea) required for a reaction to proceed.

Mechanisms & Properties:
• Substrate Binding: The reactant (substrate) binds to a specific region called the Active Site.
• Induced Fit Model: The enzyme slightly changes shape to grip the substrate tightly.
• Environmental Factors:
  - Temperature: High heat denatures the enzyme (unfolds 3D tertiary structure).
  - pH: Deviations from optimal pH disrupt ionic/hydrogen bonding at active site.

Enzyme Inhibition:
• Competitive Inhibition: Inhibitor binds DIRECTLY to active site, blocking substrate.
• Non-Competitive (Allosteric) Inhibition: Inhibitor binds elsewhere, altering active site shape.
""",

    "DNA REPLICATION": """
=================================================================
TOPIC: DNA REPLICATION (SEMI-CONSERVATIVE)
=================================================================
The process of copying DNA before cell division (S-phase of Interphase).

Key Enzymes Involved:
1. Helicase: Unwinds and unzips the DNA double helix at the Replication Fork.
2. Primase: Lays down short RNA primers to provide a 3'-OH starting point.
3. DNA Polymerase III: Synthesizes new DNA strand in the 5' -> 3' direction.
   • Leading Strand: Continuous synthesis toward the replication fork.
   • Lagging Strand: Discontinuous synthesis away from fork, creating Okazaki Fragments.
4. DNA Polymerase I: Replaces RNA primers with DNA nucleotides.
5. DNA Ligase: Joins Okazaki fragments together via phosphodiester bonds.
""",

    "GENE REGULATION": """
=================================================================
TOPIC: GENE REGULATION & THE LAC OPERON
=================================================================
Cells control which genes are expressed to conserve energy and adapt.

The Lac Operon (Prokaryotic Model for Lactose Digestion):
• Promoter: Binding site for RNA Polymerase.
• Operator: On/Off switch where a Repressor Protein can bind.
• Repressor Bound (No Lactose): Blocks RNA Polymerase -> Genes OFF.
• Allolactose Present (Inducer): Binds repressor, changing its shape so it detaches -> Genes ON.

Eukaryotic Regulation:
Controlled via Transcription Factors, Enhancers, Histone modification (Acetylation/Methylation),
and alternative splicing.
""",

    "POST-TRANSLATIONAL MODIFICATION": """
=================================================================
TOPIC: POST-TRANSLATIONAL MODIFICATIONS (PTMs)
=================================================================
After a polypeptide chain is assembled at the ribosome, it often requires chemical 
modifications to become active or be directed to its cellular destination.

Common Modifications:
• Phosphorylation: Addition of a phosphate group by Kinases (turns enzymes ON/OFF).
• Glycosylation: Addition of carbohydrate chains in Golgi apparatus (for cell recognition).
• Proteolytic Cleavage: Trimming the protein chain to activate it (e.g., Proinsulin -> Active Insulin).
• Ubiquitination: Tagging damaged/old proteins with Ubiquitin for destruction by proteasomes.
"""
}

# Complete Standard Genetic Code Dictionary (All 64 Codons)
CODON_TABLE = {
    "UUU": "Phenylalanine", "UUC": "Phenylalanine", "UUA": "Leucine", "UUG": "Leucine",
    "CUU": "Leucine", "CUC": "Leucine", "CUA": "Leucine", "CUG": "Leucine",
    "AUU": "Isoleucine", "AUC": "Isoleucine", "AUA": "Isoleucine", "AUG": "Methionine (START)",
    "GUU": "Valine", "GUC": "Valine", "GUA": "Valine", "GUG": "Valine",
    "UCU": "Serine", "UCC": "Serine", "UCA": "Serine", "UCG": "Serine",
    "CCU": "Proline", "CCC": "Proline", "CCA": "Proline", "CCG": "Proline",
    "ACU": "Threonine", "ACC": "Threonine", "ACA": "Threonine", "ACG": "Threonine",
    "GCU": "Alanine", "GCC": "Alanine", "GCA": "Alanine", "GCG": "Alanine",
    "UAU": "Tyrosine", "UAC": "Tyrosine", "UAA": "STOP", "UAG": "STOP",
    "CAU": "Histidine", "CAC": "Histidine", "CAA": "Glutamine", "CAG": "Glutamine",
    "AAU": "Asparagine", "AAC": "Asparagine", "AAA": "Lysine", "AAG": "Lysine",
    "GAU": "Aspartic Acid", "GAC": "Aspartic Acid", "GAA": "Glutamic Acid", "GAG": "Glutamic Acid",
    "UGU": "Cysteine", "UGC": "Cysteine", "UGA": "STOP", "UGG": "Tryptophan",
    "CGU": "Arginine", "CGC": "Arginine", "CGA": "Arginine", "CGG": "Arginine",
    "AGU": "Serine", "AGC": "Serine", "AGA": "Arginine", "AGG": "Arginine",
    "GGU": "Glycine", "GGC": "Glycine", "GGA": "Glycine", "GGG": "Glycine"
}


def search_engine():
    """Main router loop for the Genetics & Biology module."""
    while True:
        print("\n" + "=" * 70)
        print("          BIOLOGY SEARCH ENGINE: KNOWLEDGE BASE & SIMULATORS")
        print("=" * 70)
        print("RECOMMENDED SEARCH TOPICS:")
        print(" • Protein            • Amino Acid       • DNA             • RNA")
        print(" • Transcription      • Translation      • Folding         • Mutation")
        print(" • Enzymes            • DNA Replication  • Gene Regulation • Post-Translational")
        print(" " + "-" * 68)
        print("TOOLS:")
        print(" • 'Simulator'  (Standard DNA -> mRNA -> Protein translation)")
        print(" • 'Mutate'     (Interactive DNA Mutation Simulator)")
        print(" • 'EXIT'       (Return to Main Menu)")
        print("-" * 70)

        query = input("Search Topic, Tool, or Keyword > ").strip().upper()

        if query == "EXIT":
            print("\nReturning to Main Menu...")
            break
        elif query == "SIMULATOR":
            run_simulator()
        elif query == "MUTATE":
            run_mutation_simulator()
        else:
            matches = []
            for key, content in BIOLOGY_DATABASE.items():
                if query in key or key in query:
                    matches.append((key, content))
            
            if matches:
                print(f"\n[+] Found {len(matches)} matching topic(s):")
                for key, content in matches:
                    print(content)
            else:
                print(f"\n[!] No matching topics found for '{query}'.")
                print("Try typing a keyword like 'DNA', 'Enzymes', 'Replication', or 'Mutate'.")
        
        input("\nPress ENTER to perform another search...")


def run_simulator():
    """Simulates DNA -> mRNA Transcription and tRNA Translation."""
    print("\n=================================================================")
    print("      INTERACTIVE DNA -> mRNA -> AMINO ACID SIMULATOR")
    print("=================================================================")

    dna_input = input("\nEnter a DNA Template strand (or press ENTER for default 'TAC CGA AAA CCT ATT'): ").strip().upper()
    if not dna_input:
        dna_input = "TAC CGA AAA CCT ATT"

    clean_dna = dna_input.replace(" ", "")
    print(f"\n[1] Input DNA Template Strand: {dna_input}")

    # Transcription using str.translate
    trans_map = str.maketrans("TACG", "AUGC")
    mrna_seq = clean_dna.translate(trans_map)

    codons = [mrna_seq[i:i+3] for i in range(0, len(mrna_seq), 3)]
    print(f"[2] Transcribed mRNA Codons:    {' '.join(codons)}")

    # Translation
    print("\n[3] Step-by-step Translation at Ribosome:")
    protein = []
    anticodon_map = str.maketrans("AUGC", "UACG")

    for idx, codon in enumerate(codons, 1):
        if len(codon) < 3:
            print(f"    Codon {idx} [{codon}]: Incomplete codon ignored.")
            continue
        
        anticodon = codon.translate(anticodon_map)
        aa = CODON_TABLE.get(codon, "Unknown Amino Acid")
        
        print(f"    Codon {idx} ({codon}) <-> tRNA Anticodon ({anticodon}) brings: {aa}")
        
        if "STOP" in aa:
            print("    --> STOP codon reached. Ribosome dissociates.")
            break
        protein.append(aa)

    print("\nFinal Formed Polypeptide Chain:")
    print(" -> ".join(protein) if protein else "No valid protein formed.")


def run_mutation_simulator():
    """Demonstrates Point Mutations (Silent, Missense, Nonsense)."""
    print("\n=================================================================")
    print("            MUTATION SIMULATOR: SEE POINT MUTATIONS IN ACTION")
    print("=================================================================")
    
    # Corrected DNA Template (Uses Thymine 'T', not Uracil 'U')
    original_dna = "TAC CGA AAA ATT"  
    print(f"Original DNA Template: {original_dna}")
    
    trans_map = str.maketrans("TACG", "AUGC")
    
    # Translate original
    orig_clean = original_dna.replace(" ", "")
    orig_mrna = orig_clean.translate(trans_map)
    orig_codons = [orig_mrna[i:i+3] for i in range(0, len(orig_mrna), 3)]
    orig_protein = [CODON_TABLE.get(c, "Unknown") for c in orig_codons]
    
    print(f"Original Protein Chain: {' -> '.join(orig_protein)}")
    print("-" * 65)

    print("\nSelect a Mutation Type to Apply:")
    print("1. Silent Mutation (Substitution resulting in SAME amino acid)")
    print("2. Missense Mutation (Substitution resulting in DIFFERENT amino acid)")
    print("3. Nonsense Mutation (Substitution creating an early STOP codon)")
    
    choice = input("\nEnter choice (1-3): ").strip()

    if choice == "1":
        mutated_dna = "TAC CGG AAA ATT"  # CGA -> CGG (Both produce Alanine in mRNA)
        print("\n--> Applied Silent Mutation in Codon 2")
    elif choice == "2":
        mutated_dna = "TAC TGA AAA ATT"  # Changes amino acid
        print("\n--> Applied Missense Mutation in Codon 2")
    elif choice == "3":
        mutated_dna = "TAC ACT AAA ATT"  # Transcribed to UGA (STOP)
        print("\n--> Applied Nonsense Mutation in Codon 2")
    else:
        print("Invalid choice. Defaulting to Missense demo.")
        mutated_dna = "TAC TGA AAA ATT"

    # Translate mutated
    mut_clean = mutated_dna.replace(" ", "")
    mut_mrna = mut_clean.translate(trans_map)
    mut_codons = [mut_mrna[i:i+3] for i in range(0, len(mut_mrna), 3)]
    
    mut_protein = []
    for c in mut_codons:
        aa = CODON_TABLE.get(c, "Unknown")
        if "STOP" in aa:
            mut_protein.append("STOP [Terminated]")
            break
        mut_protein.append(aa)

    print(f"Mutated DNA Strand:     {mutated_dna}")
    print(f"Mutated Protein Chain:  {' -> '.join(mut_protein)}")


if __name__ == "__main__":
    search_engine()