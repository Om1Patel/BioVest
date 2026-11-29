"""
database/pipelines.py
Tracks pharmaceutical pipelines, clinical phases, mechanisms of action, 
target genes/pathways, and associated diseases for tracked biotech/pharma companies.
"""

DRUGS = {
    "Casgevy (Exagamglogene autotemcel)": {
        "ticker": "CRSP",
        "company": "CRISPR Therapeutics / Vertex",
        "phase": "Approved",
        "mechanism": "CRISPR/Cas9 gene editing to reactivate fetal hemoglobin",
        "target": "BCL11A enhancer / HBG1/2",
        "indication": "Sickle Cell Disease & Beta-Thalassemia"
    },
    "Trikafta": {
        "ticker": "VRTX",
        "company": "Vertex Pharmaceuticals",
        "phase": "Approved",
        "mechanism": "Triple combination CFTR modulator therapy (elexacaftor/tezacaftor/ivacaftor)",
        "target": "CFTR protein (F508del mutation rescue)",
        "indication": "Cystic Fibrosis in patients aged 2+ with specific mutations"
    },
    "VX-548": {
        "ticker": "VRTX",
        "company": "Vertex Pharmaceuticals",
        "phase": "Phase 3 / Regulatory Review",
        "mechanism": "Selective NaV1.8 inhibitor for non-opioid pain management",
        "target": "SCN10A gene / Nav1.8 voltage-gated sodium channel",
        "indication": "Acute and Neuropathic Pain"
    },
    "Tirzepatide": {
        "ticker": "LLY",
        "company": "Eli Lilly",
        "phase": "Approved",
        "mechanism": "Dual GIP and GLP-1 receptor agonist",
        "target": "GIPR / GLP1R receptors",
        "indication": "Type 2 Diabetes & Obesity"
    },
    "Donanemab": {
        "ticker": "LLY",
        "company": "Eli Lilly",
        "phase": "Approved",
        "mechanism": "Monoclonal antibody targeting aggregated amyloid-beta",
        "target": "N3pG amyloid-beta plaque",
        "indication": "Early Alzheimer's Disease"
    },
    "mRNA-1273": {
        "ticker": "MRNA",
        "company": "Moderna",
        "phase": "Approved",
        "mechanism": "Lipid nanoparticle-encapsulated mRNA encoding spike glycoprotein",
        "target": "SARS-CoV-2 Spike Protein",
        "indication": "COVID-19 Vaccination"
    },
    "mRNA-4157": {
        "ticker": "MRNA",
        "company": "Moderna",
        "phase": "Phase 2/3",
        "mechanism": "Personalized cancer vaccine encoding neoantigens",
        "target": "Tumor Neoantigens / T-Cell Activation",
        "indication": "Melanoma & Adjuvant Squamous Cell Carcinoma"
    },
    "Skyrizi": {
        "ticker": "ABBV",
        "company": "AbbVie",
        "phase": "Approved",
        "mechanism": "Humanized monoclonal antibody inhibiting interleukin-23",
        "target": "IL-23 p19 subunit",
        "indication": "Plaque Psoriasis, Psoriatic Arthritis, & Crohn's Disease"
    },
    "Rinvoq": {
        "ticker": "ABBV",
        "company": "AbbVie",
        "phase": "Approved",
        "mechanism": "Selective Janus kinase inhibitor (JAK1)",
        "target": "JAK1 signaling pathway",
        "indication": "Rheumatoid Arthritis, Atopic Dermatitis, Ulcerative Colitis"
    },
    "Biktarvy": {
        "ticker": "GILD",
        "company": "Gilead Sciences",
        "phase": "Approved",
        "mechanism": "Fixed-dose combination of integrase strand transfer inhibitor and NRTIs",
        "target": "HIV-1 integrase and reverse transcriptase",
        "indication": "HIV-1 Infection"
    },
    "Trodelvy": {
        "ticker": "GILD",
        "company": "Gilead Sciences",
        "phase": "Approved",
        "mechanism": "Antibody-drug conjugate targeting Trop-2 linked to SN-38",
        "target": "Trophoblast cell surface antigen 2 (Trop-2)",
        "indication": "Triple-Negative Breast Cancer & Urothelial Cancer"
    },
    "Imfinzi": {
        "ticker": "AZN",
        "company": "AstraZeneca",
        "phase": "Approved",
        "mechanism": "Monoclonal antibody blocking PD-L1 interaction with PD-1 and CD80",
        "target": "Programmed cell death ligand 1 (PD-L1)",
        "indication": "Non-Small Cell Lung Cancer & Small Cell Lung Cancer"
    },
    "Enhertu": {
        "ticker": "AZN",
        "company": "AstraZeneca / Daiichi Sankyo",
        "phase": "Approved",
        "mechanism": "HER2-directed antibody-drug conjugate with topoisomerase I inhibitor payload",
        "target": "HER2 receptor overexpression",
        "indication": "HER2-positive Breast, Gastric, and Lung Cancers"
    }
}

DISEASES = {
    "Sickle Cell Disease": {
        "genetic_cause": "Mutation in the HBB gene (substitution of glutamic acid with valine)",
        "mechanism": "Abnormal hemoglobin polymerization causing erythrocyte sickling, vaso-occlusion, and hemolytic anemia",
        "linked_drugs": ["Casgevy (Exagamglogene autotemcel)"]
    },
    "Cystic Fibrosis": {
        "genetic_cause": "Mutations in the CFTR gene (most commonly F508del)",
        "mechanism": "Dysfunction or absence of CFTR chloride channels leading to thick, viscous mucus accumulation in lungs and pancreas",
        "linked_drugs": ["Trikafta"]
    },
    "Type 2 Diabetes": {
        "genetic_cause": "Polygenic predisposition combined with insulin resistance and beta-cell dysfunction",
        "mechanism": "Impaired glucose homeostasis, decreased insulin sensitivity, and reduced incretin effect",
        "linked_drugs": ["Tirzepatide"]
    },
    "Early Alzheimer's Disease": {
        "genetic_cause": "Complex genetic risk factors including APOE ε4 alleles alongside sporadic protein misfolding",
        "mechanism": "Extracellular accumulation of amyloid-beta plaques leading to neuroinflammation and synaptic dysfunction",
        "linked_drugs": ["Donanemab"]
    },
    "Plaque Psoriasis": {
        "genetic_cause": "Immune-mediated polygenic predisposition involving HLA alleles",
        "mechanism": "Overactivation of the IL-23/Th17 inflammatory axis driving keratinocyte hyperproliferation",
        "linked_drugs": ["Skyrizi"]
    },
    "HIV-1 Infection": {
        "genetic_cause": "Viral retrovirus infection utilizing host cellular machinery",
        "mechanism": "Infection and depletion of CD4+ T-lymphocytes leading to acquired immunodeficiency",
        "linked_drugs": ["Biktarvy"]
    },
    "Non-Small Cell Lung Cancer": {
        "genetic_cause": "Somatic mutations in oncogenes (EGFR, KRAS, ALK) and checkpoint evasion",
        "mechanism": "Uncontrolled cellular proliferation and evasion of immune surveillance via PD-L1 signaling",
        "linked_drugs": ["Imfinzi", "Enhertu"]
    }
}