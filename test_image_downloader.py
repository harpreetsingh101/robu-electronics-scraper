import json

from utils.image_downloader import download_product_images


def main():

    # Load scraped products
    with open(
        "data/products.json",
        "r",
        encoding="utf-8"
    ) as file:

        products = json.load(file)

    print("\n" + "=" * 70)
    print("TESTING IMAGE DOWNLOAD FOR ALL PRODUCTS")
    print("=" * 70)

    print(
        f"Products found: {len(products)}"
    )

    total_images = 0
    successful_products = 0

    for index, product in enumerate(
        products,
        start=1
    ):

        print("\n" + "=" * 70)
        print(
            f"PRODUCT {index}/{len(products)}"
        )
        print("=" * 70)

        print(
            product.get(
                "product_name",
                "Unknown"
            )
        )

        downloaded = download_product_images(
            product
        )

        total_images += len(downloaded)

        if downloaded:
            successful_products += 1

    print("\n" + "=" * 70)
    print("ALL IMAGE DOWNLOADS COMPLETE")
    print("=" * 70)

    print(
        f"Products processed : {len(products)}"
    )

    print(
        f"Products with images downloaded : "
        f"{successful_products}"
    )

    print(
        f"Total images downloaded : "
        f"{total_images}"
    )

    print("=" * 70)


if __name__ == "__main__":
    main()