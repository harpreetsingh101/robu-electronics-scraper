import json

from utils.pdf_handler import (
    download_pdf,
    extract_pdf_text
)


def main():

    # Load products from JSON
    with open(
        "data/products.json",
        "r",
        encoding="utf-8"
    ) as file:

        products = json.load(file)

    print("\n" + "=" * 70)
    print("TESTING PDF DOWNLOAD")
    print("=" * 70)

    print(
        f"Products found: {len(products)}"
    )

    successful_downloads = 0
    successful_extractions = 0

    for index, product in enumerate(
        products,
        start=1
    ):

        print("\n" + "=" * 70)
        print(
            f"PRODUCT {index}/{len(products)}"
        )
        print("=" * 70)

        product_name = product.get(
            "product_name",
            "Unknown"
        )

        sku = product.get(
            "sku",
            "unknown"
        )

        pdf_url = product.get(
            "pdf_url",
            ""
        )

        print(f"Product : {product_name}")
        print(f"SKU     : {sku}")

        if not pdf_url:

            print("No PDF URL found.")

            continue

        print(f"PDF URL : {pdf_url}")

        # Download PDF
        pdf_path = download_pdf(
            pdf_url,
            sku
        )

        if not pdf_path:

            print("PDF download failed.")

            continue

        successful_downloads += 1

        # Extract PDF text
        text = extract_pdf_text(
            pdf_path
        )

        if text:

            successful_extractions += 1

            print("\nExtracted text preview:")
            print("-" * 70)

            print(
                text[:500]
            )

            print("-" * 70)

        else:

            print(
                "No text extracted from PDF."
            )

    print("\n" + "=" * 70)
    print("PDF TEST COMPLETE")
    print("=" * 70)

    print(
        f"Products processed       : {len(products)}"
    )

    print(
        f"PDFs downloaded           : "
        f"{successful_downloads}"
    )

    print(
        f"PDFs with extracted text : "
        f"{successful_extractions}"
    )

    print("=" * 70)


if __name__ == "__main__":
    main()