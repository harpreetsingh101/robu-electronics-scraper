from fastapi import FastAPI, HTTPException
import sqlite3
import json
import os


app = FastAPI(
    title="Robu Electronics Product API",
    description="REST API for scraped Robu.in product data",
    version="1.0.0"
)


# ============================================================
# DATABASE PATH
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATABASE_PATH = os.path.join(
    BASE_DIR,
    "database",
    "products.db"
)


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_connection():

    connection = sqlite3.connect(
        DATABASE_PATH
    )

    connection.row_factory = sqlite3.Row

    return connection


# ============================================================
# CONVERT DATABASE ROW TO JSON
# ============================================================

def product_to_dict(row):

    product = dict(row)

    # Convert JSON strings back to Python objects
    try:
        product["specifications"] = json.loads(
            product["specifications"]
        )
    except:
        product["specifications"] = {}

    try:
        product["images"] = json.loads(
            product["images"]
        )
    except:
        product["images"] = []

    return product


# ============================================================
# HEALTH CHECK
# ============================================================

@app.get("/health")
def health():

    return {
        "status": "success",
        "message": "Robu Product API is running"
    }


# ============================================================
# GET ALL PRODUCTS
# ============================================================

@app.get("/products")
def get_products():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM products
        ORDER BY id
        """
    )

    rows = cursor.fetchall()

    connection.close()

    products = []

    for row in rows:

        products.append(
            product_to_dict(row)
        )

    return {
        "total_products": len(products),
        "products": products
    }


# ============================================================
# SEARCH PRODUCTS
# ============================================================

@app.get("/products/search")
def search_products(q: str):

    if not q.strip():

        raise HTTPException(
            status_code=400,
            detail="Search query cannot be empty"
        )

    connection = get_connection()

    cursor = connection.cursor()

    search_term = f"%{q}%"

    cursor.execute(
        """
        SELECT *
        FROM products
        WHERE
            product_name LIKE ?
            OR sku LIKE ?
            OR brand LIKE ?
            OR description LIKE ?
        ORDER BY id
        """,
        (
            search_term,
            search_term,
            search_term,
            search_term
        )
    )

    rows = cursor.fetchall()

    connection.close()

    products = []

    for row in rows:

        products.append(
            product_to_dict(row)
        )

    return {
        "query": q,
        "total_results": len(products),
        "products": products
    }


# ============================================================
# GET PRODUCT BY SKU
# ============================================================

@app.get("/products/{sku}")
def get_product_by_sku(sku: str):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT *
        FROM products
        WHERE sku = ?
        """,
        (sku,)
    )

    row = cursor.fetchone()

    connection.close()

    if row is None:

        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product_to_dict(row)