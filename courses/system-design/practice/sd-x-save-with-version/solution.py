def save_with_version(db, event_id, description, expected_version) -> bool:
    """Save only if nobody else has saved since expected_version was read."""
    with db:
        cur = db.execute(
            "UPDATE event_pages SET description = ?, version = version + 1 "
            "WHERE event_id = ? AND version = ?",
            (description, event_id, expected_version),
        )
    return cur.rowcount == 1
