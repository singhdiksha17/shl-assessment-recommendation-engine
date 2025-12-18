from playwright.sync_api import sync_playwright
import pandas as pd
import time

START_URL = "https://www.shl.com/solutions/products/product-catalog/"

def scrape_shl_catalogue():
    results = []
    seen = set()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(START_URL, timeout=60000)

        # wait for products to load
        page.wait_for_timeout(5000)

        while True:
            cards = page.query_selector_all("a[href*='/products/']")

            for card in cards:
                href = card.get_attribute("href")
                name = card.inner_text().strip()

                if not href or not name:
                    continue

                if "job-solutions" in href.lower():
                    continue

                url = "https://www.shl.com" + href

                if url not in seen:
                    seen.add(url)
                    results.append({
                        "assessment_name": name,
                        "assessment_url": url
                    })

            print(f"Collected so far: {len(results)}")

            # try clicking "Load more" button
            load_more = page.query_selector("button:has-text('Load more')")
            if load_more:
                load_more.click()
                page.wait_for_timeout(4000)
            else:
                break

        browser.close()

    return pd.DataFrame(results)

if __name__ == "__main__":
    print("Scraping SHL catalog using Playwright...")
    df = scrape_shl_catalogue()
    print(f"Total assessments scraped: {len(df)}")

    df.to_csv("data/raw/shl_catalogue_raw.csv", index=False)
    print("Saved to data/raw/shl_catalogue_raw.csv")

