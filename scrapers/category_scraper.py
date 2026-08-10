from selenium.webdriver.common.by import By
import time


def clean_url(url):

    if not url:
        return None

    url = url.split("?")[0]
    url = url.rstrip("/")

    return url


def cloudflare_detected(driver):

    try:

        title = driver.title.lower()

        body = driver.find_element(
            By.TAG_NAME,
            "body"
        ).text.lower()

        if "just a moment" in title:
            return True

        if "performing security verification" in body:
            return True

        if "verify you are human" in body:
            return True

        if "__cf_chl_" in driver.current_url:
            return True

        return False

    except Exception:

        return False


def get_product_links(driver):

    product_urls = []

    print("\nSearching for product links...")

    # --------------------------------------------------
    # Find every <a> element
    # --------------------------------------------------

    links = driver.find_elements(
        By.TAG_NAME,
        "a"
    )

    print(
        f"Total links on page: {len(links)}"
    )

    # --------------------------------------------------
    # Extract product URLs
    # --------------------------------------------------

    for link in links:

        try:

            href = link.get_attribute("href")

            if not href:
                continue

            href = clean_url(href)

            if not href:
                continue

            # Only Robu product pages
            if not href.startswith(
                "https://robu.in/product/"
            ):
                continue

            # Avoid product-category URLs
            if "/product-category/" in href:
                continue

            if href not in product_urls:

                product_urls.append(href)

        except Exception:

            continue

    return product_urls


def load_all_products(driver):

    print("\nLoading products...")

    previous_height = 0

    for _ in range(10):

        driver.execute_script(
            "window.scrollTo("
            "0, document.body.scrollHeight"
            ");"
        )

        time.sleep(2)

        current_height = driver.execute_script(
            "return document.body.scrollHeight"
        )

        if current_height == previous_height:

            break

        previous_height = current_height

    # Return to top
    driver.execute_script(
        "window.scrollTo(0, 0);"
    )

    time.sleep(1)


def scrape_category(driver, category_url):

    print("\n" + "=" * 70)
    print("SMART ELEX PRODUCT SCRAPER")
    print("=" * 70)

    print("\nStarting URL:")
    print(category_url)

    # ==================================================
    # OPEN CATEGORY
    # ==================================================

    print("\nOpening category page...")

    driver.get(category_url)

    time.sleep(8)

    print("\nCurrent URL:")
    print(driver.current_url)

    print("\nPage Title:")
    print(driver.title)

    # ==================================================
    # CLOUDFLARE CHECK
    # ==================================================

    if cloudflare_detected(driver):

        print("\n" + "=" * 70)
        print("CLOUDFLARE VERIFICATION DETECTED")
        print("=" * 70)

        print(
            "\nComplete the Cloudflare verification "
            "in the Chrome window."
        )

        print(
            "Wait until the actual Robu category page "
            "with products is visible."
        )

        input(
            "\nPress ENTER after the actual "
            "category page is visible..."
        )

        time.sleep(5)

        # Check again
        if cloudflare_detected(driver):

            print("\nCloudflare is still active.")

            print(
                "The browser is still on the verification "
                "page."
            )

            return []

    # ==================================================
    # LOAD PAGE
    # ==================================================

    load_all_products(driver)

    # ==================================================
    # GET PRODUCTS
    # ==================================================

    product_urls = get_product_links(driver)

    # ==================================================
    # RESULT
    # ==================================================

    print("\n" + "=" * 70)
    print("PRODUCTS FOUND")
    print("=" * 70)

    for index, url in enumerate(
        product_urls,
        start=1
    ):

        print(
            f"{index}. {url}"
        )

    print("=" * 70)

    print(
        f"Total Products : "
        f"{len(product_urls)}"
    )

    # ==================================================
    # DIAGNOSTIC IF ZERO
    # ==================================================

    if len(product_urls) == 0:

        print("\nNO PRODUCT LINKS FOUND.")

        print(
            "\nCurrent page URL:"
        )

        print(
            driver.current_url
        )

        print(
            "\nCurrent page title:"
        )

        print(
            driver.title
        )

        print(
            "\nPossible reason:"
        )

        print(
            "Cloudflare may have blocked the page, "
            "or the page has not fully loaded."
        )

    return product_urls