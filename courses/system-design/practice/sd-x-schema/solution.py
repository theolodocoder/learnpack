def create_schema(db):
    """Create events, seats and bookings, with the rules enforced by the database."""
    db.execute("""CREATE TABLE events (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        price_kobo INTEGER NOT NULL CHECK (price_kobo >= 0)
    )""")
    db.execute("""CREATE TABLE seats (
        id INTEGER PRIMARY KEY,
        event_id INTEGER NOT NULL REFERENCES events(id),
        label TEXT NOT NULL,
        UNIQUE (event_id, label)
    )""")
    db.execute("""CREATE TABLE bookings (
        id INTEGER PRIMARY KEY,
        seat_id INTEGER NOT NULL UNIQUE REFERENCES seats(id),
        user_id INTEGER NOT NULL,
        price_paid_kobo INTEGER NOT NULL CHECK (price_paid_kobo >= 0)
    )""")
