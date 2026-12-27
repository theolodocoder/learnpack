def drain_time(backlog, arrival_per_s, capacity_per_s):
    """Seconds until the backlog is empty, or None if that never happens."""
    # TODO: handle an empty backlog, then a queue that cannot catch up, then the normal case
    return -1.0


print(drain_time(600, 10, 40))   # want 20.0
