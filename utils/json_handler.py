import json
import os


def save_to_json(product_data):

    # Create downloads folder if it doesn't exist
    os.makedirs("downloads", exist_ok=True)

    file_path = "downloads/products.json"

    # ==========================
    # Load existing products
    # ==========================
    if os.path.exists(file_path):

        with open(file_path, "r", encoding="utf-8") as file:

            try:
                products = json.load(file)
            except json.JSONDecodeError:
                products = []

    else:
        products = []

    # ==========================
    # Add new product
    # ==========================
    products.append(product_data)

    # ==========================
    # Save all products
    # ==========================
    with open(file_path, "w", encoding="utf-8") as file:

        json.dump(
            products,
            file,
            indent=4,
            ensure_ascii=False
        )

    print(f"\n✅ Product saved to {file_path}")