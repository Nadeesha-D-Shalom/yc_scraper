# YC Startup Data Scraper

This project collects structured data for 500 Y Combinator startups from YC’s publicly available company dataset.  
The extracted fields include company name, batch, and short description, and the results are exported to a CSV file.

## Approach

I explored multiple data access strategies, including inspecting the YC website and attempting HTML-based extraction. I identified that most founder-related data is not present in static HTML due to React-based rendering and client-side data loading. I therefore relied on YC’s public dataset as the primary, stable source for company-level information.

## Note on founder data

The public YC company dataset does not include founder names or LinkedIn URLs for most companies. I validated this by inspecting the dataset and attempting HTML extraction, which is limited due to React-based rendering. As a result, founder enrichment is handled as a separate step using search-based techniques (e.g., Google/LinkedIn lookup), which I prototyped but did not fully automate to avoid scraping abuse and rate limits.
