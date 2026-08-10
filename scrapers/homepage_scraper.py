from bs4 import BeautifulSoup
import time


def scrape_homepage(driver, home_url):

    # ==========================
    # Open Homepage
    # ==========================
    driver.get(home_url)

    time.sleep(3)

    # ==========================
    # Check for Cloudflare
    # ==========================
    page_title = driver.title.lower()

    if "just a moment" in page_title or "security verification" in driver.page_source.lower():

        print("\nCloudflare verification detected.")
        print("Complete the verification in the browser.")
        input("\nAfter the page loads normally, press ENTER here...")

    # ==========================
    # Parse HTML
    # ==========================
    soup = BeautifulSoup(driver.page_source, "html.parser")

    # ==========================
    # Store Category URLs
    # ==========================
    category_urls = []

    category_links = soup.select(
        "a[href*='/product-category/']"
    )

    for link in category_links:

        url = link.get("href")

        if url:

            # Convert relative URL to absolute
            if url.startswith("/"):
                url = "https://robu.in" + url

            # Remove duplicates
            if url not in category_urls:
                category_urls.append(url)

    # ==========================
    # Print Category URLs
    # ==========================
    print("\nFound Categories")
    print("=" * 60)

    for i, url in enumerate(category_urls, start=1):
        print(f"{i}. {url}")

    print("=" * 60)
    print(f"Total Categories : {len(category_urls)}")

    return category_urls