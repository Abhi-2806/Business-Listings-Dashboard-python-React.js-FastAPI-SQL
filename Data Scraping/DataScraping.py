import time
import random
import pandas as pd
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
from playwright_stealth import Stealth

CITIES = ["Mumbai", "Delhi", "Bangalore", "Pune", "Hyderabad"]
CATEGORIES = ["Restaurants", "Hotels", "Hospitals", "Gyms", "IT-Companies"]
TARGET_ROWS = 520


def scrape_justdial():
    listings = []

    with sync_playwright() as p:
        # Use your real installed Google Chrome with automation flags disabled
        browser = p.chromium.launch(
            channel="chrome",
            headless=False,
            args=["--disable-blink-features=AutomationControlled"]
        )
        context = browser.new_context(
            viewport={"width": 1366, "height": 768},
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/131.0.0.0 Safari/537.36"
            )
        )
        page = context.new_page()
        Stealth().apply_stealth_sync(page)  # Updated v2+ stealth method

        for city in CITIES:
            for category in CATEGORIES:
                if len(listings) >= TARGET_ROWS:
                    break

                url = f"https://www.justdial.com/{city}/{category}"
                print(f"Scraping {city} - {category} | Total so far: {len(listings)}")

                try:
                    page.goto(url, timeout=45000, wait_until="domcontentloaded")
                    time.sleep(random.uniform(3, 5))

                    # Check if Akamai WAF blocked the page
                    page_html = page.content()
                    if "edgesuite.net" in page_html or "Access Denied" in page_html:
                        print(f"Blocked by Akamai WAF on {url}. Stopping early.")
                        break

                    # Close any login popup
                    page.keyboard.press("Escape")

                    # Scroll down gradually to trigger lazy-loaded listings
                    for _ in range(5):
                        page.mouse.wheel(0, random.randint(800, 1200))
                        time.sleep(random.uniform(1.5, 2.5))

                    soup = BeautifulSoup(page.content(), "html.parser")
                    cards = soup.select('div[class*="resultbox_info"]')

                    for card in cards:
                        name = card.select_one('h2, [class*="resultbox_title_anchor"]')
                        if not name:
                            continue

                        addr = card.select_one('[class*="resultbox_address"], [class*="locatcity"]')
                        phone = card.select_one('[class*="callcontent"], a[href^="tel:"]')
                        phone_text = phone.get_text(strip=True) if phone else "Not Available"

                        if phone_text.lower() in ["show number", "call now", ""]:
                            phone_text = "Not Available"

                        listings.append({
                            "business_name": name.get_text(strip=True),
                            "category": category.replace("-", " "),
                            "city": city,
                            "address": addr.get_text(strip=True) if addr else f"{city}, India",
                            "phone": phone_text,
                            "source": "Justdial"
                        })

                    print(f"  -> Found {len(cards)} cards on page.")

                except Exception as e:
                    print(f"Skipped {url}: {e}")

                time.sleep(random.uniform(4, 6))

            if len(listings) >= TARGET_ROWS:
                break

        browser.close()

    # Deduplicate and export to CSV
    if listings:
        df = pd.DataFrame(listings).drop_duplicates(subset=["business_name", "city"])
        df.to_csv("justdial_listings.csv", index=False)
        print(f"\nFinished! Saved {len(df)} unique listings to justdial_listings.csv")
    else:
        print("\n0 listings collected (IP likely still flagged by Akamai).")


if __name__ == "__main__":
    scrape_justdial()