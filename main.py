import json
import os
from datetime import datetime

from scrapers.browser import launch_browser
from scrapers.category_scraper import scrape_category
from scrapers.product_scraper import scrape_product

from database.database import create_database, insert_products

from utils.image_downloader import download_product_images
from utils.pdf_handler import download_pdf, extract_pdf_text


def main():

    driver = launch_browser()

    try:

        category_url = (
            "https://robu.in/product-category/"
            "smartelex-programmer-modules/"
        )

        print("\n" + "=" * 70)
        print("ROBU ELECTRONICS SCRAPER")
        print("=" * 70)

        print("\nStarting Category:")
        print(category_url)

        # ==========================================
        # STEP 1: GET PRODUCT URLS
        # ==========================================

        product_urls = scrape_category(
            driver,
            category_url
        )

        print("\n" + "=" * 70)
        print("PRODUCT URL RESULT")
        print("=" * 70)

        print(f"Products Found : {len(product_urls)}")

        for i, url in enumerate(product_urls, start=1):
            print(f"{i}. {url}")

        print("=" * 70)

        if not product_urls:

            print("\nNo product URLs found.")

            input("\nPress ENTER to exit...")

            return

        # ==========================================
        # STEP 2: SCRAPE ALL PRODUCTS
        # ==========================================

        all_products = []

        print("\n" + "=" * 70)
        print("SCRAPING ALL PRODUCTS")
        print("=" * 70)

        for index, product_url in enumerate(
            product_urls,
            start=1
        ):

            print("\n" + "=" * 70)
            print(
                f"SCRAPING PRODUCT "
                f"{index}/{len(product_urls)}"
            )
            print("=" * 70)

            print("\nURL:")
            print(product_url)

            try:

                product_data = scrape_product(
                    driver,
                    product_url
                )

                if product_data:

                    # ==================================
                    # PROJECT METADATA
                    # ==================================

                    product_data["source_website"] = "robu.in"

                    product_data["category"] = (
                        "SmartElex Programmer Modules"
                    )

                    product_data["crawl_timestamp"] = (
                        datetime.now().isoformat()
                    )

                    print(
                        "\nProduct scraped successfully."
                    )

                    # ==================================
                    # DOWNLOAD PRODUCT IMAGES
                    # ==================================

                    print("\nDownloading product images...")

                    try:

                        downloaded_images = (
                            download_product_images(
                                product_data
                            )
                        )

                        product_data[
                            "local_images"
                        ] = downloaded_images

                        print(
                            f"Images downloaded: "
                            f"{len(downloaded_images)}"
                        )

                    except Exception as e:

                        print(
                            "\nIMAGE DOWNLOAD ERROR:"
                        )

                        print(e)

                        product_data[
                            "local_images"
                        ] = []

                    # ==================================
                    # DOWNLOAD PRODUCT PDF
                    # ==================================

                    print("\nProcessing product PDF...")

                    pdf_url = product_data.get(
                        "pdf_url"
                    )

                    sku = product_data.get(
                        "sku",
                        f"product_{index}"
                    )

                    try:

                        if pdf_url:

                            pdf_path = download_pdf(
                                pdf_url,
                                sku
                            )

                            product_data[
                                "local_pdf"
                            ] = pdf_path

                            # ==============================
                            # EXTRACT PDF TEXT
                            # ==============================

                            if pdf_path:

                                pdf_text = (
                                    extract_pdf_text(
                                        pdf_path
                                    )
                                )

                                product_data[
                                    "pdf_text"
                                ] = pdf_text

                                print(
                                    "PDF text extraction "
                                    "completed."
                                )

                            else:

                                product_data[
                                    "pdf_text"
                                ] = ""

                        else:

                            print(
                                "No PDF available."
                            )

                            product_data[
                                "local_pdf"
                            ] = None

                            product_data[
                                "pdf_text"
                            ] = ""

                    except Exception as e:

                        print(
                            "\nPDF PROCESSING ERROR:"
                        )

                        print(e)

                        product_data[
                            "local_pdf"
                        ] = None

                        product_data[
                            "pdf_text"
                        ] = ""

                    # ==================================
                    # ADD PRODUCT
                    # ==================================

                    all_products.append(
                        product_data
                    )

                    print(
                        "\nProduct processing complete."
                    )

                else:

                    print(
                        "\nProduct scraper returned "
                        "no data."
                    )

            except Exception as e:

                print(
                    "\nERROR SCRAPING PRODUCT:"
                )

                print(e)

                print(
                    "\nSkipping this product "
                    "and continuing..."
                )

                continue

        # ==========================================
        # STEP 3: SAVE JSON
        # ==========================================

        print("\n" + "=" * 70)
        print("SAVING PRODUCT DATA")
        print("=" * 70)

        os.makedirs(
            "data",
            exist_ok=True
        )

        output_file = os.path.join(
            "data",
            "products.json"
        )

        with open(
            output_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                all_products,
                file,
                indent=4,
                ensure_ascii=False
            )

        print(
            "\nJSON file saved successfully:"
        )

        print(
            os.path.abspath(output_file)
        )

        # ==========================================
        # STEP 4: SAVE TO SQLITE DATABASE
        # ==========================================

        print("\n" + "=" * 70)
        print("SAVING PRODUCTS TO DATABASE")
        print("=" * 70)

        try:

            create_database()

            if all_products:

                insert_products(
                    all_products
                )

                print(
                    "\nDatabase insertion successful."
                )

            else:

                print(
                    "\nNo products available "
                    "for database insertion."
                )

        except Exception as e:

            print(
                "\nDATABASE ERROR:"
            )

            print(e)

        # ==========================================
        # STEP 5: FINAL RESULT
        # ==========================================

        print("\n" + "=" * 70)
        print("SCRAPING COMPLETE")
        print("=" * 70)

        print(
            f"Product URLs found : "
            f"{len(product_urls)}"
        )

        print(
            f"Products scraped successfully : "
            f"{len(all_products)}"
        )

        print(
            f"JSON records saved : "
            f"{len(all_products)}"
        )

        print(
            f"Database records processed : "
            f"{len(all_products)}"
        )

        print("=" * 70)

        # ==========================================
        # PRINT SCRAPED PRODUCTS
        # ==========================================

        print("\nSCRAPED PRODUCTS")
        print("-" * 70)

        for index, product in enumerate(
            all_products,
            start=1
        ):

            print(
                f"{index}. "
                f"{product.get('product_name', 'Unknown')}"
            )

        print("=" * 70)

        input("\nPress ENTER to exit...")

    finally:

        driver.quit()


if __name__ == "__main__":
    main()