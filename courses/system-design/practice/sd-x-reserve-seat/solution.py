def reserve_seat(db, seat_id, user_id) -> bool:
    """Give a free seat to user_id. True if this call got it."""
    with db:   # commits at the end, rolls back on an error
        cur = db.execute(
            "UPDATE seats SET held_by = ? WHERE id = ? AND held_by IS NULL",
            (user_id, seat_id),
        )
    return cur.rowcount == 1
