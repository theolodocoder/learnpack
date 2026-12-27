def rewrite_query() -> str:
    """The daily sales query, rewritten so created_at is compared without a function around it."""
    # date(:day, '+1 day') is worked out once, so the index on created_at still helps.
    return """SELECT id, user_id, created_at FROM bookings
              WHERE created_at >= :day AND created_at < date(:day, '+1 day')
              ORDER BY created_at, id"""
