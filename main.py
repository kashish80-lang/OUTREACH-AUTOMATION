from services.ocean import get_similar_companies
from services.prospeo import find_contacts
from services.brevo import send_email

def main():

    seed_domain = input("Enter company domain: ")

    print("\nFinding similar companies...")
    companies = get_similar_companies(seed_domain)

    print(f"\nFound {len(companies)} companies")

    all_contacts = []

    for company in companies:

        print(f"\nSearching contacts for {company}")

        contacts = find_contacts(company)

        for c in contacts:

            if c.get("email"):

                all_contacts.append({
                    "company": company,
                    "name": c["name"],
                    "email": c["email"]
                })

    print(f"\nFound {len(all_contacts)} contacts")

    print("\n===== SAFETY CHECK =====")

    for c in all_contacts[:5]:

        print(
            f"{c['name']} | {c['email']} | {c['company']}"
        )

    proceed = input("\nSend emails? (y/n): ")

    if proceed.lower() != "y":
        print("Cancelled")
        return

    for c in all_contacts:

        print("\n" + "="*50)
        print(f"Sending outreach to: {c['name']}")
        print(f"Email: {c['email']}")
        print(f"Company: {c['company']}")
        print("="*50)


        send_email(
            c["email"],
            c["name"],
            c["company"]
        )

    print("\nDone!")

if __name__ == "__main__":
    main()