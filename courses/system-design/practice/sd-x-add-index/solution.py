def add_index(db):
    """Create exactly one index that serves QUERY without a scan or a sort."""
    # user_id first (equality), then created_at (the sort). SQLite reads it backwards for DESC.
    db.execute("CREATE INDEX bookings_user_created ON bookings (user_id, created_at)")
