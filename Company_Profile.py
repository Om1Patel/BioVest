print("===========================")
print("    Welcome to BioVest")
print("===========================")

company = input("Enter the company name: ")

print()

if company.lower() == "moderna":
    print("You have selected Moderna.")

    description = input("Would you like to view a brief description of Moderna? (yes/no): ")

    if description.lower() == "yes":
        print("Moderna is a biotechnology company that focuses on drug discovery and development based on messenger RNA (mRNA).")
        print("Moderna is known for its COVID-19 vaccine, which was one of the first vaccines to be authorized for emergency use during the pandemic.")
        print("The company was founded in 2010 and is headquartered in Cambridge, Massachusetts.")
        print("Moderna's CEO is Stéphane Bancel.")
        print("The company's market capitalization is approximately $21.76 billion.")
        print("Moderna's ticker symbol is MRNA.")

    company_profile = input("Would you like to view the company profile? (yes/no): ")

    if company_profile.lower() == "yes":
        print("========== COMPANY PROFILE ==========")
        print("Company: Moderna")
        print("Ticker: MRNA")
        print("Industry: Biotechnology")
        print("Market Cap: $21.76 Billion")
        print("CEO: Stéphane Bancel")
        print("Headquarters: Cambridge, Massachusetts")
        print("Founded: September 2010")
        print("=====================================")
if company.lower() == "pfizer":
    print("You have selected Pfizer.")

    description = input("Would you like to view a brief description of Pfizer? (yes/no): ")

    if description.lower() == "yes":
        print("Pfizer is a multinational pharmaceutical corporation that develops and produces medicines and vaccines for a wide range of medical disciplines.")
        print("Pfizer is known for its COVID-19 vaccine, which was developed in partnership with BioNTech.")
        print("The company was founded in 1849 and is headquartered in New York City, New York.")
        print("Pfizer's CEO is Albert Bourla.")
        print("The company's market capitalization is approximately $220 billion.")
        print("Pfizer's ticker symbol is PFE.")

    company_profile = input("Would you like to view the company profile? (yes/no): ")

    if company_profile.lower() == "yes":
        print("========== COMPANY PROFILE ==========")
        print("Company: Pfizer")
        print("Ticker: PFE")
        print("Industry: Pharmaceuticals")
        print("Market Cap: $220 Billion")
        print("CEO: Albert Bourla")
        print("Headquarters: New York City, New York")
        print("Founded: 1849")
        print("=====================================")



else:
    print("Sorry, that company is not in the BioVest database yet.")

print("\nThank you for using BioVest!")