def incident_scope(events: list[dict], token_id: str) -> dict | None:
    """Return first and last use, addresses, and records really read by this token."""
    used = [e for e in events if e["token_id"] == token_id]
    if not used:
        return None
    return {
        "first": min(e["time"] for e in used),
        "last": max(e["time"] for e in used),
        "ips": sorted({e["ip"] for e in used}),
        "records_read": sorted({e["record"] for e in used if e["action"] == "read" and e["status"] == 200}),
    }
