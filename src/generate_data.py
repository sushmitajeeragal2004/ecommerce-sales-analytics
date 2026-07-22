"""
generate_data.py
-----------------
Generates a realistic synthetic e-commerce dataset (customers, products,
orders, order_items) and loads it into a SQLite database.

Run:
    python src/generate_data.py
"""

import sqlite3
import random
from datetime import datetime, timedelta
from pathlib import Path
from faker import Faker

fake = Faker()
Faker.seed(42)
random.seed(42)

DB_PATH = Path(__file__).resolve().parent.parent / "data" / "ecommerce.db"
DB_PATH.parent.mkdir(exist_ok=True)

N_CUSTOMERS = 500
N_PRODUCTS = 60
N_ORDERS = 2500
CATEGORIES = ["Electronics", "Home & Kitchen", "Fashion", "Books", "Sports", "Beauty"]


def create_schema(conn):
    cur = conn.cursor()
    cur.executescript(
        """
        DROP TABLE IF EXISTS order_items;
        DROP TABLE IF EXISTS orders;
        DROP TABLE IF EXISTS products;
        DROP TABLE IF EXISTS customers;

        CREATE TABLE customers (
            customer_id INTEGER PRIMARY KEY,
            name        TEXT NOT NULL,
            city        TEXT NOT NULL,
            signup_date TEXT NOT NULL
        );

        CREATE TABLE products (
            product_id INTEGER PRIMARY KEY,
            name       TEXT NOT NULL,
            category   TEXT NOT NULL,
            price      REAL NOT NULL
        );

        CREATE TABLE orders (
            order_id    INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            order_date  TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        );

        CREATE TABLE order_items (
            order_item_id INTEGER PRIMARY KEY,
            order_id      INTEGER NOT NULL,
            product_id    INTEGER NOT NULL,
            quantity      INTEGER NOT NULL,
            unit_price    REAL NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        );
        """
    )
    conn.commit()


def seed_customers(conn):
    rows = []
    start = datetime(2023, 1, 1)
    for cid in range(1, N_CUSTOMERS + 1):
        signup = start + timedelta(days=random.randint(0, 900))
        rows.append((cid, fake.name(), fake.city(), signup.strftime("%Y-%m-%d")))
    conn.executemany("INSERT INTO customers VALUES (?,?,?,?)", rows)
    conn.commit()


def seed_products(conn):
    rows = []
    for pid in range(1, N_PRODUCTS + 1):
        category = random.choice(CATEGORIES)
        price = round(random.uniform(150, 15000), 2)
        rows.append((pid, fake.catch_phrase(), category, price))
    conn.executemany("INSERT INTO products VALUES (?,?,?,?)", rows)
    conn.commit()


def seed_orders_and_items(conn):
    cur = conn.cursor()
    cur.execute("SELECT product_id, price FROM products")
    products = cur.fetchall()

    start = datetime(2024, 1, 1)
    end = datetime(2025, 12, 31)
    days_range = (end - start).days

    order_rows = []
    item_rows = []
    item_id = 1

    for oid in range(1, N_ORDERS + 1):
        customer_id = random.randint(1, N_CUSTOMERS)
        order_date = start + timedelta(days=random.randint(0, days_range))
        order_rows.append((oid, customer_id, order_date.strftime("%Y-%m-%d")))

        n_items = random.randint(1, 4)
        chosen = random.sample(products, k=n_items)
        for product_id, price in chosen:
            qty = random.randint(1, 3)
            item_rows.append((item_id, oid, product_id, qty, price))
            item_id += 1

    conn.executemany("INSERT INTO orders VALUES (?,?,?)", order_rows)
    conn.executemany("INSERT INTO order_items VALUES (?,?,?,?,?)", item_rows)
    conn.commit()


def main():
    if DB_PATH.exists():
        DB_PATH.unlink()
    conn = sqlite3.connect(DB_PATH)
    create_schema(conn)
    seed_customers(conn)
    seed_products(conn)
    seed_orders_and_items(conn)
    conn.close()
    print(f"Database created at {DB_PATH}")
    print(f"Customers: {N_CUSTOMERS} | Products: {N_PRODUCTS} | Orders: {N_ORDERS}")


if __name__ == "__main__":
    main()
