def coalesce(requests, loader) -> dict:
    """Answer every waiting request with one load per distinct key."""
    # TODO: load each distinct key once, remembering failures too
    # TODO: give every request its result
    return {}


print(coalesce([("r1", 7), ("r2", 7), ("r3", 8)], lambda key: f"event {key}"))
# want r1 and r2 with 'event 7', and r3 with 'event 8'
