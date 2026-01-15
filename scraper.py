import requests
import pandas as pd

YC_COMPANIES_URL = "https://yc-oss.github.io/api/companies/all.json"
TARGET_COMPANY_COUNT = 500


def load_yc_companies():
    response = requests.get(YC_COMPANIES_URL, timeout=30)
    response.raise_for_status()
    return response.json()


def extract_companies_with_founders(companies, limit):
    results = []

    for company in companies[:limit]:
        founders = company.get("founders", [])

        founder_names = []
        founder_linkedins = []

        for founder in founders:
            name = founder.get("name")
            linkedin = founder.get("linkedin")

            if name:
                founder_names.append(name)
            if linkedin:
                founder_linkedins.append(linkedin)

        results.append({
            "company_name": company.get("name"),
            "batch": company.get("batch"),
            "short_description": company.get("one_liner"),
            "founder_names": "; ".join(founder_names),
            "founder_linkedin_urls": "; ".join(founder_linkedins)
        })

    return results


def main():
    companies = load_yc_companies()
    data = extract_companies_with_founders(companies, TARGET_COMPANY_COUNT)

    df = pd.DataFrame(data)
    df.to_csv("output.csv", index=False)

    print(f"Saved {len(df)} companies to output.csv")


if __name__ == "__main__":
    main()
