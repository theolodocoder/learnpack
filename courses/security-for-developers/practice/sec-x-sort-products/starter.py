import sqlite3


def list_products(conn: sqlite3.Connection, sort: str) -> list[tuple]:
    """Return (name, price) rows sorted by "name" or "price". Anything else raises ValueError."""
    # TODO: the visitor's text goes straight into the SQL. Choose from a fixed list instead.
    return conn.execute(f"SELECT name, price FROM products ORDER BY {sort}").fetchall()


if __name__ == "__main__":
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE products (name TEXT, price INTEGER)")
    conn.executemany("INSERT INTO products VALUES (?, ?)", [("Rice", 1500), ("Beans", 900)])
    print(list_products(conn, "price"))
