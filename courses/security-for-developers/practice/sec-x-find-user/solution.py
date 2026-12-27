import sqlite3


def find_user(conn: sqlite3.Connection, name: str) -> list[tuple]:
    """Return (id, name) for users with exactly this name, ordered by id."""
    return conn.execute("SELECT id, name FROM users WHERE name = ? ORDER BY id", (name,)).fetchall()
