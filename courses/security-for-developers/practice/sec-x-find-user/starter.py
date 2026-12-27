import sqlite3


def find_user(conn: sqlite3.Connection, name: str) -> list[tuple]:
    """Return (id, name) for users with exactly this name, ordered by id."""
    # TODO: the name becomes part of the command here. Use a ? placeholder instead.
    return conn.execute(f"SELECT id, name FROM users WHERE name = '{name}' ORDER BY id").fetchall()


if __name__ == "__main__":
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (id INTEGER, name TEXT, email TEXT)")
    conn.execute("INSERT INTO users VALUES (1, 'Amina', 'amina@kasuwa.example')")
    print(find_user(conn, "' OR 1=1 --"))  # want []
