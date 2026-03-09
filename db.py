import sqlite3
import pandas as pd

def load_products():
    return pd.read_csv("sample_products.csv", sep="\t", encoding="utf-8")

def init_db():
    conn = sqlite3.connect("store.db")
    c = conn.cursor()

    # Create products table
    c.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            stock INTEGER,
            price REAL
        )
    ''')

    # Create sales table
    c.execute('''
        CREATE TABLE IF NOT EXISTS sales (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER,
            quantity INTEGER,
            date TEXT,
            FOREIGN KEY(product_id) REFERENCES products(id)
        )
    ''')

    # Check if products table is empty
    c.execute("SELECT COUNT(*) FROM products")
    if c.fetchone()[0] == 0:
        # Insert sample products
        sample_products = [
            ("Lipstick", 20, 12.99),
            ("Face Cream", 15, 25.50),
            ("Perfume", 10, 45.00),
            ("Mascara", 30, 14.99),
            ("Nail Polish", 25, 9.99)
        ]
        c.executemany("INSERT INTO products (name, stock, price) VALUES (?, ?, ?)", sample_products)

    # Check if sales table is empty
    c.execute("SELECT COUNT(*) FROM sales")
    if c.fetchone()[0] == 0:
        # Insert sample sales
        sample_sales = [
            (1, 2, "2025-09-18"),
            (2, 1, "2025-09-18"),
            (3, 1, "2025-09-19"),
            (4, 3, "2025-09-19"),
            (5, 5, "2025-09-20")
        ]
        c.executemany("INSERT INTO sales (product_id, quantity, date) VALUES (?, ?, ?)", sample_sales)

    conn.commit()
    conn.close()

