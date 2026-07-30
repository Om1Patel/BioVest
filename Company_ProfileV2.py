print("================================")
print("      Welcome to BioVest!       ")
print("================================")

# ==========================
# COMPANY DATABASE
# ==========================
companies = {
    "moderna": {
        "name": "Moderna",
        "ticker": "MRNA",
        "industry": "Biotechnology",
        "market_cap": "$22.75 Billion",
        "employees": 18000,
        "headquarters": "Cambridge, Massachusetts, USA",
        "founded": 2010,
        "ceo": "Stéphane Bancel",
        "products": ["COVID-19 Vaccine", "Influenza Vaccine", "Cancer Vaccines"],
        "website": "https://www.modernatx.com/",
        "description": "Moderna is a biotechnology company focused on developing medicines and vaccines using messenger RNA (mRNA) technology."
    },
    "pfizer": {
        "name": "Pfizer",
        "ticker": "PFE",
        "industry": "Pharmaceuticals",
        "market_cap": "$220 Billion",
        "employees": 78000,
        "headquarters": "New York City, New York, USA",
        "founded": 1849,
        "ceo": "Albert Bourla",
        "products": ["COVID-19 Vaccine", "Lipitor", "Viagra", "Prevnar"],
        "website": "https://www.pfizer.com/",
        "description": "Pfizer is a multinational pharmaceutical corporation that develops and produces medicines and vaccines."
    },
    "johnson & johnson": {
        "name": "Johnson & Johnson",
        "ticker": "JNJ",
        "industry": "Healthcare",
        "market_cap": "$450 Billion",
        "employees": 135000,
        "headquarters": "New Brunswick, New Jersey, USA",
        "founded": 1886,
        "ceo": "Joaquin Duato",
        "products": ["Tylenol", "Neosporin", "Stelara"],
        "website": "https://www.jnj.com/",
        "description": "Johnson & Johnson is a multinational corporation that develops medical devices and pharmaceuticals."
    },
    "gilead sciences": {
        "name": "Gilead Sciences",
        "ticker": "GILD",
        "industry": "Biotechnology",
        "market_cap": "$90 Billion",
        "employees": 11000,
        "headquarters": "Foster City, California, USA",
        "founded": 1987,
        "ceo": "Daniel O'Day",
        "products": ["HIV Treatments", "Hepatitis C Treatments", "Veklury"],
        "website": "https://www.gilead.com/",
        "description": "Gilead Sciences is a biopharmaceutical company that discovers and commercializes innovative therapeutics."
    },
    "novavax": {
        "name": "Novavax",
        "ticker": "NVAX",
        "industry": "Biotechnology",
        "market_cap": "$4 Billion",
        "employees": 1500,
        "headquarters": "Gaithersburg, Maryland, USA",
        "founded": 1987,
        "ceo": "John C. Jacobs",
        "products": ["COVID-19 Vaccine", "Influenza Vaccine"],
        "website": "https://www.novavax.com/",
        "description": "Novavax is a biotechnology company that focuses on the development of vaccines for infectious diseases."
    },
    "astrazeneca": {
        "name": "AstraZeneca",
        "ticker": "AZN",        
        "industry": "Pharmaceuticals",
        "market_cap": "$150 Billion",
        "employees": 70000,
        "headquarters": "Cambridge, United Kingdom",
        "founded": 1999,
        "ceo": "Pascal Soriot",
        "products": ["Tagrisso", "Symbicort", "Farxiga"],
        "website": "https://www.astrazeneca.com/",
        "description": "AstraZeneca is a global biopharmaceutical company focusing on prescription medicines."
    },
    "eli lilly": {
        "name": "Eli Lilly and Company",
        "ticker": "LLY", 
        "industry": "Pharmaceuticals",
        "market_cap": "$600 Billion",
        "employees": 30000,
        "headquarters": "Indianapolis, Indiana, USA",
        "founded": 1876,
        "ceo": "David A. Ricks",
        "products": ["Mounjaro", "Zepbound", "Trulicity", "Humalog"],
        "website": "https://www.lilly.com/",
        "description": "Eli Lilly develops medicines for diabetes, obesity, oncology, and neuroscience."
    },
    "abbvie": {
        "name": "AbbVie",
        "ticker": "ABBV",
        "industry": "Pharmaceuticals",
        "market_cap": "$100 Billion",
        "employees": 20000,
        "headquarters": "North Chicago, Illinois, USA",
        "founded": 2013,
        "ceo": "Richard B. Pifer",
        "products": ["Humira", "Imbruvica", "Skyla"],
        "website": "https://www.abbvie.com/",
        "description": "AbbVie is a global biopharmaceutical company that focuses on developing innovative medicines for serious diseases."
    }
}

# Print available companies once at startup
print("\nAvailable Companies:")
for key, info in companies.items():
    print(f"- {info['name']} ({info['ticker']})")

# ==========================
# MAIN INTERACTIVE LOOP
# ==========================
while True:
    user_input = input("\nEnter company name or ticker (or 'exit' to quit): ").strip().lower()

    if user_input == 'exit':
        print("\nThank you for using BioVest! Goodbye!")
        break

    # Look up by key name OR ticker symbol
    matched_company = None
    for key, info in companies.items():
        if user_input == key or user_input == info["ticker"].lower():
            matched_company = info
            break

    if matched_company:
        print(f"\nProfile for {matched_company['name']} ({matched_company['ticker']}):")
        print(f"Description:  {matched_company['description']}")
        print(f"Industry:     {matched_company['industry']}")
        print(f"Market Cap:   {matched_company['market_cap']}")
        print(f"Employees:    {matched_company['employees']:,}")
        print(f"Headquarters: {matched_company['headquarters']}")
        print(f"Founded:      {matched_company['founded']}")
        print(f"CEO:          {matched_company['ceo']}")
        print(f"Products:     {', '.join(matched_company['products'])}")
        print(f"Website:      {matched_company['website']}")
        print("-" * 40)
    else:
        print("Company not found. Please try entering a full name or valid ticker.")