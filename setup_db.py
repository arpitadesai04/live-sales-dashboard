import random
from pathlib import Path

from db import connect, create_order

with connect() as conn:
    conn.execute(Path(__file__).with_name("schema.sql").read_text())
    for _ in range(150):
        create_order(conn, days_ago=random.uniform(0, 30), use_stock=False)
print("Database ready")
