import sqlite3
import json
import os


# ============================================================
# DATABASE PATH
# ============================================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATABASE_DIR = os.path.join(BASE_DIR, "database")

DATABASE_FILE = os.path.join(
    DATABASE_DIR,
    "products.db"
)


# ============================================================
# CREATE DATABASE
# ============================================================

def create_database():

    os.makedirs(
        DATABASE_DIR,
        exist_ok=True
    )

    connection = sqlite3.connect(
        DATABASE_FILE
    )

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            product_url TEXT UNIQUE,

            product_name TEXT,

            sku TEXT,

            brand TEXT,

            price TEXT,

            availability TEXT,

            specifications TEXT,

            description TEXT,

            images TEXT,

            pdf_url TEXT,

            source_website TEXT,

            category TEXT,

            crawl_timestamp TEXT

        )
    """)

    connection.commit()

    connection.close()

    print(
        f"Database created: {DATABASE_FILE}"
    )


# ============================================================
# INSERT PRODUCT
# ============================================================

def insert_product(product):

    connection = sqlite3.connect(
        DATABASE_FILE
    )

    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO products (

            product_url,
            product_name,
            sku,
            brand,
            price,
            availability,
            specifications,
            description,
            images,
            pdf_url,
            source_website,
            category,
            crawl_timestamp

        )

        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (

        product.get("product_url", ""),

        product.get("product_name", ""),

        product.get("sku", ""),

        product.get("brand", ""),

        product.get("price", ""),

        product.get("availability", ""),

        json.dumps(
            product.get("specifications", {}),
            ensure_ascii=False
        ),

        product.get("description", ""),

        json.dumps(
            product.get("images", []),
            ensure_ascii=False
        ),

        product.get("pdf_url", ""),

        product.get("source_website", ""),

        product.get("category", ""),

        product.get("crawl_timestamp", "")

    ))

    connection.commit()

    connection.close()


# ============================================================
# INSERT ALL PRODUCTS
# ============================================================

def insert_products(products):

    create_database()

    for product in products:

        insert_product(product)

    print(
        f"\n{len(products)} products inserted into database."
    )


# ============================================================
# GET ALL PRODUCTS
# ============================================================

def get_all_products():

    connection = sqlite3.connect(
        DATABASE_FILE
    )

    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM products"
    )

    rows = cursor.fetchall()

    connection.close()

    return [
        dict(row)
        for row in rows
    ]


# ============================================================
# SEARCH PRODUCTS
# ============================================================

def search_products(keyword):

    connection = sqlite3.connect(
        DATABASE_FILE
    )

    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    search = f"%{keyword}%"

    cursor.execute("""
        SELECT *
        FROM products
        WHERE product_name LIKE ?
           OR sku LIKE ?
           OR brand LIKE ?
           OR description LIKE ?
    """, (
        search,
        search,
        search,
        search
    ))

    rows = cursor.fetchall()

    connection.close()

    return [
        dict(row)
        for row in rows
    ]


# ============================================================
# TEST DATABASE
# ============================================================

if __name__ == "__main__":

    create_database()

    products = get_all_products()

    print(
        f"Products currently in database: {len(products)}"
    )