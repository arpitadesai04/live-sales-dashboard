import time

from db import connect, create_order

print("Creating an order every 5 seconds. Press Ctrl+C to stop.")
with connect() as conn:
    conn.autocommit = True
    while True:
        create_order(conn)
        time.sleep(5)
