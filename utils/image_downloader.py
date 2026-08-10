import os
import requests
from urllib.parse import urlparse


def download_image(image_url, sku):
    """
    Download one product image.

    Images are saved in:
    downloads/images/<SKU>/
    """

    if not image_url:
        print("No image URL provided.")
        return None

    # Create folder
    folder = os.path.join(
        "downloads",
        "images",
        str(sku)
    )

    os.makedirs(folder, exist_ok=True)

    # Get filename from URL
    parsed_url = urlparse(image_url)
    filename = os.path.basename(parsed_url.path)

    if not filename:
        filename = "image.jpg"

    filepath = os.path.join(
        folder,
        filename
    )

    try:

        print(f"Downloading image:")
        print(image_url)

        response = requests.get(
            image_url,
            timeout=30
        )

        response.raise_for_status()

        with open(
            filepath,
            "wb"
        ) as file:

            file.write(
                response.content
            )

        print(
            f"Image saved: {filepath}"
        )

        return filepath

    except requests.RequestException as e:

        print(
            f"Image download failed: {e}"
        )

        return None


def download_product_images(product):
    """
    Download all images belonging to one product.
    """

    sku = product.get(
        "sku",
        "unknown"
    )

    images = product.get(
        "images",
        []
    )

    print("\n" + "=" * 70)
    print(
        f"DOWNLOADING IMAGES FOR SKU: {sku}"
    )
    print("=" * 70)

    if not images:

        print("No images found.")

        return []

    downloaded_files = []

    for index, image_url in enumerate(
        images,
        start=1
    ):

        print(
            f"\nImage {index}/{len(images)}"
        )

        filepath = download_image(
            image_url,
            sku
        )

        if filepath:

            downloaded_files.append(
                filepath
            )

    print("\n" + "-" * 70)

    print(
        f"Images downloaded: "
        f"{len(downloaded_files)}/{len(images)}"
    )

    print("-" * 70)

    return downloaded_files