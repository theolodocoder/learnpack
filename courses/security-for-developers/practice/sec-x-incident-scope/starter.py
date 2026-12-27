def incident_scope(events: list[dict], token_id: str) -> dict | None:
    """Return first and last use, addresses, and records really read by this token."""
    # TODO: keep only this token's events (return None if there are none)
    # TODO: count a record as read only when the read succeeded
    return {"first": 0, "last": 0, "ips": [], "records_read": []}


if __name__ == "__main__":
    print(incident_scope([], "k7"))  # want None
