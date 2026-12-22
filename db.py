import random

import psycopg
from psycopg.rows import dict_row

PASSWORD = "1005"  


def connect():
    return psycopg.connect(
        host="localhost", port=5432, dbname="salesdb",
        user="postgres", password=PASSWORD, row_factory=dict_row,
    )


def create_order(conn, days_ago=0, use_stock=True):
    """Create one random order. All steps are saved together or not at all."""
    with conn.transaction():
        p = conn.execute(
            "SELECT * FROM products WHERE stock > 0 ORDER BY random() LIMIT 1 FOR UPDATE"
        ).fetchone()
        if not p:
            return
        qty = min(p["stock"], random.randint(1, 3))
        order = conn.execute(
            "INSERT INTO orders (total, created_at) "
            "VALUES (%s, now() - %s * interval '1 day') RETURNING id",
            (p["price"] * qty, days_ago),
        ).fetchone()
        conn.execute("INSERT INTO order_items VALUES (%s, %s, %s, %s)",
                     (order["id"], p["id"], qty, p["price"]))
        if use_stock:
            conn.execute("UPDATE products SET stock = stock - %s WHERE id = %s",
                         (qty, p["id"]))
