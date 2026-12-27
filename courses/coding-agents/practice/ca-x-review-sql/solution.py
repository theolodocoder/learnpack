def find_user(conn, name):
    """Return the (id, name) row for this customer, or None."""
    return conn.execute("SELECT id, name FROM customers WHERE name = ?", (name,)).fetchone()
