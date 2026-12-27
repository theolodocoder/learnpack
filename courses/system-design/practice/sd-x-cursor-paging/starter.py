import sqlite3

MAX_PAGE = 50


def list_events(db, limit, cursor=None):
    """One page of events, newest first, and the cursor for the next page (or None)."""
    # TODO: cap the limit
    # TODO: if there is a cursor, decode it and continue after that row (bad cursor: ValueError)
    # TODO: order by created_at and id, and return a cursor only if more rows are left
    return [], None


db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE events (id INTEGER PRIMARY KEY, title TEXT NOT NULL, created_at INTEGER NOT NULL)")
db.executemany("INSERT INTO events VALUES (?, ?, ?)",
               [(1, "Book fair", 500), (2, "Food market", 600), (3, "Film club", 800),
                (4, "Comedy", 800), (5, "Jazz night", 900)])
page, cursor = list_events(db, 2)
print(page)   # want [(5, 'Jazz night', 900), (4, 'Comedy', 800)]
