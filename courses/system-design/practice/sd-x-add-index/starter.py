import sqlite3

QUERY = """SELECT id, event_id, created_at FROM bookings
WHERE user_id = ? ORDER BY created_at DESC LIMIT 20"""


def add_index(db):
    """Create exactly one index that serves QUERY without a scan or a sort."""
    # TODO: db.execute("CREATE INDEX ... ON bookings (...)")


db = sqlite3.connect(":memory:")
db.execute("""CREATE TABLE bookings (
    id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, event_id INTEGER NOT NULL, created_at TEXT NOT NULL)""")
add_index(db)
for row in db.execute("EXPLAIN QUERY PLAN " + QUERY, (7,)):
    print(row[3])
# before: SCAN bookings, then USE TEMP B-TREE FOR ORDER BY
