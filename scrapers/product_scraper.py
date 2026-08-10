from bs4 import BeautifulSoup
import json
import time


def get_product_json_ld(soup):

    scripts = soup.find_all(
        "script",
        type="application/ld+json"
    )

    for script in scripts:

        try:

            data = json.loads(
                script.string or script.get_text()
            )

            if isinstance(data, dict):

                product_type = data.get("@type")

                if (
                    product_type == "Product"
                    or (
                        isinstance(product_type, list)
                        and "Product" in product_type
                    )
                ):
                    return data

            if isinstance(data, list):

                for item in data:

                    if not isinstance(item, dict):
                        continue

                    product_type = item.get("@type")

                    if (
                        product_type == "Product"
                        or (
                            isinstance(product_type, list)
                            and "Product" in product_type
                        )
                    ):
                        return item

        except Exception:
            continue

    return {}


def clean_image_url(url):

    if not url:
        return ""

    return url


def extract_specifications(soup):

    specifications = {}

    # =====================================================
    # FIND PRODUCT DESCRIPTION
    # =====================================================

    description_div = soup.select_one(
        ".product-description-detail"
    )

    if not description_div:
        return specifications

    lines = [
        line.strip()
        for line in description_div.stripped_strings
        if line.strip()
    ]

    # =====================================================
    # FIND SPECIFICATION SECTION
    # =====================================================

    start_index = None

    for i, line in enumerate(lines):

        if line.lower() == "specification":
            start_index = i + 1
            break

    if start_index is None:
        return specifications

    # =====================================================
    # KNOWN SPECIFICATION KEYS
    # =====================================================

    known_fields = [
        "Item Type",
        "USB",
        "Supported protocols",
        "UART",
        "SPI",
        "Operating Voltage",
        "Shipping Weight",
        "Shipping Dimensions",
        "Operating Voltage",
        "Input Voltage",
        "Output Voltage",
        "Working Voltage",
        "Current",
        "Interface",
        "Communication Interface",
        "Baud Rate",
        "Frequency",
        "Dimensions",
        "Weight",
        "Material",
        "Color",
        "Resolution",
        "Accuracy",
        "Range",
        "Sensor Type",
        "Connector",
        "Power Supply",
    ]

    stop_words = [
        "warranty",
        "reviews",
        "review",
        "qna",
        "q&a",
        "other info",
        "faq",
        "attachments",
        "related articles",
    ]

    i = start_index

    while i < len(lines):

        current = lines[i].strip()

        # =================================================
        # STOP AT NEXT SECTION
        # =================================================

        if current.lower() in stop_words:
            break

        # =================================================
        # FORMAT 1
        #
        # Item Type:
        # Breakout
        # =================================================

        if current.endswith(":"):

            key = current[:-1].strip()

            if i + 1 < len(lines):

                value = lines[i + 1].strip()

                if (
                    value
                    and value.lower()
                    not in stop_words
                ):

                    specifications[key] = value

                    i += 2
                    continue

        # =================================================
        # FORMAT 2
        #
        # USB
        # USB 2.0 Full-Speed
        # =================================================

        matched_key = None

        for field in known_fields:

            if current.lower() == field.lower():

                matched_key = field
                break

        if matched_key:

            if i + 1 < len(lines):

                value = lines[i + 1].strip()

                # Don't use another field as value
                is_next_key = False

                for field in known_fields:

                    if value.lower() == field.lower():

                        is_next_key = True
                        break

                if not is_next_key:

                    if (
                        value
                        and value.lower()
                        not in stop_words
                    ):

                        specifications[
                            matched_key
                        ] = value

                        i += 2
                        continue

        i += 1

    return specifications


def extract_pdf_url(soup):

    pdf_url = ""

    for link in soup.find_all(
        "a",
        href=True
    ):

        href = link.get(
            "href",
            ""
        )

        text = link.get_text(
            " ",
            strip=True
        ).lower()

        if (
            ".pdf" in href.lower()
            or "data sheet" in text
            or "datasheet" in text
        ):

            pdf_url = href
            break

    return pdf_url


def scrape_product(driver, url):

    print("\n" + "=" * 70)
    print("PRODUCT SCRAPER")
    print("=" * 70)

    print("\nOpening:")
    print(url)

    # =====================================================
    # OPEN PRODUCT PAGE
    # =====================================================

    driver.get(url)

    time.sleep(5)

    print("\nCurrent URL:")
    print(driver.current_url)

    print("\nPage Title:")
    print(driver.title)

    # =====================================================
    # CLOUDFLARE CHECK
    # =====================================================

    try:

        page_text = driver.find_element(
            "tag name",
            "body"
        ).text.lower()

    except Exception:

        page_text = ""

    if (
        "just a moment" in driver.title.lower()
        or "verify you are human" in page_text
        or "performing security verification" in page_text
    ):

        print("\n" + "=" * 70)
        print("CLOUDFLARE DETECTED")
        print("=" * 70)

        print(
            "\nComplete verification in Chrome."
        )

        print(
            "Wait until the actual product page is visible."
        )

        input(
            "\nPress ENTER after the product page is visible..."
        )

        time.sleep(3)

    # =====================================================
    # PARSE HTML
    # =====================================================

    soup = BeautifulSoup(
        driver.page_source,
        "html.parser"
    )

    # =====================================================
    # JSON-LD
    # =====================================================

    product_json = get_product_json_ld(
        soup
    )

    if not product_json:

        print("\n" + "=" * 70)
        print("PRODUCT JSON-LD NOT FOUND")
        print("=" * 70)

        return {}

    print("\n" + "=" * 70)
    print("PRODUCT JSON-LD FOUND")
    print("=" * 70)

    # =====================================================
    # PRODUCT NAME
    # =====================================================

    product_name = product_json.get(
        "name",
        ""
    )

    # =====================================================
    # SKU
    # =====================================================

    sku = product_json.get(
        "sku",
        ""
    )

    # =====================================================
    # BRAND
    # =====================================================

    brand = ""

    brand_data = product_json.get(
        "brand",
        {}
    )

    if isinstance(
        brand_data,
        dict
    ):

        brand = brand_data.get(
            "name",
            ""
        )

    elif isinstance(
        brand_data,
        str
    ):

        brand = brand_data

    # =====================================================
    # PRICE
    # =====================================================

    price = ""

    offers = product_json.get(
        "offers",
        {}
    )

    if isinstance(
        offers,
        list
    ):

        if offers:
            offers = offers[0]

    if isinstance(
        offers,
        dict
    ):

        price_value = offers.get(
            "price",
            ""
        )

        if price_value:

            price = f"₹ {price_value}"

    # =====================================================
    # AVAILABILITY
    # =====================================================

    availability = ""

    if isinstance(
        offers,
        dict
    ):

        availability_url = offers.get(
            "availability",
            ""
        )

        if "InStock" in availability_url:

            availability = "In Stock"

        elif "OutOfStock" in availability_url:

            availability = "Out of Stock"

        elif "PreOrder" in availability_url:

            availability = "Pre-Order"

        else:

            availability = availability_url

    # =====================================================
    # DESCRIPTION
    # =====================================================

    description = product_json.get(
        "description",
        ""
    )

    description_div = soup.select_one(
        ".product-description-detail"
    )

    if description_div:

        page_description = description_div.get_text(
            "\n",
            strip=True
        )

        if page_description:

            if page_description.startswith(
                "Description"
            ):

                page_description = (
                    page_description[
                        len("Description"):
                    ].strip()
                )

            description = page_description

    # =====================================================
    # IMAGES
    # =====================================================

    images = []

    image_data = product_json.get(
        "image",
        []
    )

    if isinstance(
        image_data,
        str
    ):

        image_data = [
            image_data
        ]

    if isinstance(
        image_data,
        list
    ):

        for image_url in image_data:

            image_url = clean_image_url(
                image_url
            )

            if (
                image_url
                and image_url not in images
            ):

                images.append(
                    image_url
                )

    # =====================================================
    # SPECIFICATIONS
    # =====================================================

    specifications = extract_specifications(
        soup
    )

    # =====================================================
    # PDF
    # =====================================================

    pdf_url = extract_pdf_url(
        soup
    )

    # =====================================================
    # PRODUCT DATA
    # =====================================================

    product_data = {

        "product_url": url,

        "product_name": product_name,

        "sku": sku,

        "brand": brand,

        "price": price,

        "availability": availability,

        "specifications": specifications,

        "description": description,

        "images": images,

        "pdf_url": pdf_url,
    }

    # =====================================================
    # PRINT PRODUCT DETAILS
    # =====================================================

    print("\n" + "=" * 70)
    print("PRODUCT DETAILS")
    print("=" * 70)

    print(
        "\nProduct Name :",
        product_name
    )

    print(
        "SKU          :",
        sku
    )

    print(
        "Brand        :",
        brand
    )

    print(
        "Price        :",
        price
    )

    print(
        "Availability :",
        availability
    )

    print(
        "PDF URL      :",
        pdf_url
    )

    # =====================================================
    # SPECIFICATIONS
    # =====================================================

    print("\nSpecifications")
    print("-" * 40)

    if specifications:

        for key, value in specifications.items():

            print(
                f"{key} : {value}"
            )

    else:

        print(
            "No specifications found."
        )

    # =====================================================
    # DESCRIPTION
    # =====================================================

    print("\nDescription")
    print("-" * 40)

    print(description)

    # =====================================================
    # IMAGES
    # =====================================================

    print("\nImages")
    print("-" * 40)

    for image in images:

        print(image)

    # =====================================================
    # FINAL DATA
    # =====================================================

    print("\n" + "=" * 70)
    print("PRODUCT DATA")
    print("=" * 70)

    print(product_data)

    print("\n" + "=" * 70)
    print("PRODUCT SCRAPING TEST COMPLETE")
    print("=" * 70)

    return product_data