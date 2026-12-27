import sqlite3


def create_schema(db):
    """Create events, seats and bookings, with the rules enforced by the database."""
    # TODO: add NOT NULL, CHECK, UNIQUE and REFERENCES where the rules need them,
    #       then create seats and bookings
    db.execute("""CREATE TABLE events (
        id INTEGER PRIMARY KEY,
        title TEXT,
        price_kobo INTEGER
    )""")


db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys = ON")
create_schema(db)
print([row[0] for row in db.execute("SELECT name FROM sqlite_master WHERE type = 'table'")])
# want ['events', 'seats', 'bookings']
