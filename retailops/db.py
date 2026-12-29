"""Synthetic SQLite source of truth. Read queries are parameterized."""
import sqlite3
from .config import DB

ORDERS = [
    ("ORD-1024", "C001", "Headphones", "electronics", "shipped", "TRK-1001", "2026-12-30"),
    ("ORD-1025", "C001", "Cotton shirt", "clothing", "delivered", "TRK-1002", "2026-12-25"),
    ("ORD-1026", "C002", "Coffee maker", "electronics", "delayed", "TRK-1003", "2026-12-29"),
    ("ORD-1027", "C002", "Personalized mug", "personalized", "pending", None, "2027-01-02"),
    ("ORD-1028", "C001", "Soap set", "hygiene", "delivered", "TRK-1005", "2026-12-26"),
]
SHIPMENTS = [
    ("TRK-1001", "In transit", "Chennai sorting hub", "2026-12-30"),
    ("TRK-1002", "Delivered", "Delivery address", "2026-12-25"),
    ("TRK-1003", "Delayed", "Regional sorting hub", "2026-12-29"),
    ("TRK-1005", "Delivered", "Delivery address", "2026-12-26"),
]

def initialize():
    DB.parent.mkdir(exist_ok=True)
    with sqlite3.connect(DB) as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS orders (
          order_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL,
          item TEXT NOT NULL, category TEXT NOT NULL, status TEXT NOT NULL,
          tracking_id TEXT, estimated_delivery TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS shipments (
          tracking_id TEXT PRIMARY KEY, status TEXT NOT NULL, location TEXT NOT NULL,
          estimated_delivery TEXT NOT NULL);
        """)
        conn.executemany("INSERT OR IGNORE INTO orders VALUES (?,?,?,?,?,?,?)", ORDERS)
        conn.executemany("INSERT OR IGNORE INTO shipments VALUES (?,?,?,?)", SHIPMENTS)

def read_connection():
    conn = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn

def get_order(order_id, identity):
    # Staff can see records for support use; customers only see their own.
    sql = "SELECT order_id,item,category,status,tracking_id,estimated_delivery FROM orders WHERE order_id=?"
    params = [order_id]
    if identity.role != "staff":
        sql += " AND customer_id=?"
        params.append(identity.customer_id)
    with read_connection() as conn:
        row = conn.execute(sql, params).fetchone()
        return dict(row) if row else None

def get_tracking(order_id, identity):
    # Re-enforce order authorization at the tracking tool boundary.
    order = get_order(order_id, identity)
    if not order or not order["tracking_id"]:
        return None
    with read_connection() as conn:
        row = conn.execute("SELECT * FROM shipments WHERE tracking_id=?", (order["tracking_id"],)).fetchone()
        return dict(row) if row else None

if __name__ == "__main__":
    initialize()
    print(f"Initialized {DB}")
