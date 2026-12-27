import sqlite3


def save_with_version(db, event_id, description, expected_version) -> bool:
    """Save only if nobody else has saved since expected_version was read."""
    # TODO: update the row only when its version still matches, and add 1 to the version
    return None


db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE event_pages (event_id INTEGER PRIMARY KEY, description TEXT NOT NULL, version INTEGER NOT NULL)")
db.execute("INSERT INTO event_pages VALUES (1, 'Doors at 6', 3)")
db.commit()
print(save_with_version(db, 1, "Doors at 7", 3))   # want True
print(save_with_version(db, 1, "Doors at 8", 3))   # want False
