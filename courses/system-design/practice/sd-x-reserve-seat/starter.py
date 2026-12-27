import sqlite3


def reserve_seat(db, seat_id, user_id) -> bool:
    """Give a free seat to user_id. True if this call got it."""
    # TODO: this version reads, then writes. Another request can slip in between.
    row = db.execute("SELECT held_by FROM seats WHERE id = ?", (seat_id,)).fetchone()
    if row is None or row[0] is not None:
        return False
    with db:
        db.execute("UPDATE seats SET held_by = ? WHERE id = ?", (user_id, seat_id))
    return True


db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE seats (id INTEGER PRIMARY KEY, label TEXT NOT NULL, held_by INTEGER)")
db.execute("INSERT INTO seats VALUES (1, 'A1', NULL)")
db.commit()
print(reserve_seat(db, 1, 7), reserve_seat(db, 1, 8))   # True False, but it can still sell a seat twice
