def find_user(conn, name):
    """Return the (id, name) row for this customer, or None."""
    # TODO: keep the value out of the SQL text
    query = f"SELECT id, name FROM customers WHERE name = '{name}'"
    return conn.execute(query).fetchone()
