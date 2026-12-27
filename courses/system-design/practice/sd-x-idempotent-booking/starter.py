import json
import sqlite3

KEY_TTL = 86_400   # 24 hours


class KeyConflict(Exception):
    """The same key was sent with a different request."""


def create_booking(db, key, request, now) -> dict:
    """Create a booking once per key. Repeats get the stored response."""
    # TODO: look the key up first (same request, different request, expired)
    # TODO: insert the booking and the key in one transaction
    return {}


db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE bookings (id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL, seat_id INTEGER NOT NULL UNIQUE)")
db.execute("""CREATE TABLE idempotency_keys (
    key TEXT PRIMARY KEY, request TEXT NOT NULL, response TEXT NOT NULL, created_at INTEGER NOT NULL)""")
print(create_booking(db, "k1", {"user_id": 7, "seat_id": 1}, now=0))
# want {'booking_id': 1, 'user_id': 7, 'seat_id': 1}
