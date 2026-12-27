import sqlite3

ORDER = {"name": "name", "price": "price, name"}  # visitor's word -> SQL written by us


def list_products(conn: sqlite3.Connection, sort: str) -> list[tuple]:
    """Return (name, price) rows sorted by "name" or "price". Anything else raises ValueError."""
    if sort not in ORDER:
        raise ValueError("sort must be 'name' or 'price'")
    return conn.execute(f"SELECT name, price FROM products ORDER BY {ORDER[sort]}").fetchall()
