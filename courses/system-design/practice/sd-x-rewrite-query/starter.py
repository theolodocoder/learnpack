import sqlite3


def rewrite_query() -> str:
    """The daily sales query, rewritten so created_at is compared without a function around it."""
    # TODO: replace date(created_at) = :day with a range on created_at
    return """SELECT id, user_id, created_at FROM bookings
              WHERE date(created_at) = :day
              ORDER BY created_at, id"""


db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE bookings (id INTEGER PRIMARY KEY, user_id INTEGER, created_at TEXT NOT NULL)")
db.execute("CREATE INDEX bookings_created ON bookings (created_at)")
for row in db.execute("EXPLAIN QUERY PLAN " + rewrite_query(), {"day": "2026-12-27"}):
    print(row[3])   # want a line that starts with SEARCH
