def drain_time(backlog, arrival_per_s, capacity_per_s):
    """Seconds until the backlog is empty, or None if that never happens."""
    if backlog == 0:
        return 0.0
    spare = capacity_per_s - arrival_per_s
    if spare <= 0:
        return None
    return backlog / spare
