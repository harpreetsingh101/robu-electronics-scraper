import json
import os
import sys

# Allow Python to find database.py
DATABASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

PROJECT_DIR = os.path.dirname(
    DATABASE_DIR
)

sys.path.insert(
    0,
    DATABASE_DIR
)

from database import create_database, insert_products


# ============================================================
# JSON FILE
# ============================================================

JSON_FILE = os.path.join(
    PROJECT_DIR,
    "data",
    "products.json"
)


# ============================================================
# IMPORT JSON TO DATABASE
# ============================================================

def import_json_to_database():

    print("=" * 70)
    print("IMPORTING PRODUCTS INTO DATABASE")
    print("=" * 70)

    # Create database
    create_database()

    # Check JSON file
    if not os.path.exists(JSON_FILE):

        print(
            "\nJSON file not found:"
        )

        print(JSON_FILE)

        return

    # Read JSON
    with open(
        JSON_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        products = json.load(file)

    print(
        f"\nProducts found in JSON: "
        f"{len(products)}"
    )

    # Insert products
    insert_products(products)

    print("\n" + "=" * 70)
    print("IMPORT COMPLETE")
    print("=" * 70)


# ============================================================
# MAIN
# ============================================================

if __name__ == "__main__":

    import_json_to_database()