MAX_PAGE = 50


def list_events(db, limit, cursor=None):
    """One page of events, newest first, and the cursor for the next page (or None)."""
    limit = min(limit, MAX_PAGE)
    where, params = "", []
    if cursor is not None:                       # "" is a bad cursor, not a missing one
        created_at, event_id = (int(part) for part in cursor.split("_"))   # ValueError if malformed
        where = "WHERE (created_at, id) < (?, ?)"
        params = [created_at, event_id]
    rows = db.execute(
        f"SELECT id, title, created_at FROM events {where} ORDER BY created_at DESC, id DESC LIMIT ?",
        [*params, limit + 1],                    # one extra row tells us whether more are left
    ).fetchall()
    page = rows[:limit]
    more = len(rows) > limit
    return page, f"{page[-1][2]}_{page[-1][0]}" if more else None
