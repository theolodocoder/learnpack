import json

KEY_TTL = 86_400   # 24 hours


class KeyConflict(Exception):
    """The same key was sent with a different request."""


def create_booking(db, key, request, now) -> dict:
    """Create a booking once per key. Repeats get the stored response."""
    row = db.execute(
        "SELECT request, response, created_at FROM idempotency_keys WHERE key = ?", (key,)
    ).fetchone()
    if row and now - row[2] < KEY_TTL:
        if json.loads(row[0]) != request:
            raise KeyConflict(f"key {key!r} was already used for a different request")
        return json.loads(row[1])

    with db:   # both rows commit together, or neither does
        cur = db.execute(
            "INSERT INTO bookings (user_id, seat_id) VALUES (?, ?)",
            (request["user_id"], request["seat_id"]),
        )
        response = {"booking_id": cur.lastrowid, "user_id": request["user_id"], "seat_id": request["seat_id"]}
        if row:   # it expired
            db.execute("DELETE FROM idempotency_keys WHERE key = ?", (key,))
        # A plain INSERT: if two copies of one request race, the primary key stops the second.
        db.execute(
            "INSERT INTO idempotency_keys VALUES (?, ?, ?, ?)",
            (key, json.dumps(request), json.dumps(response), now),
        )
    return response
