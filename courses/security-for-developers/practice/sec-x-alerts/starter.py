import json


def alerts(lines: list[str], threshold: int, window: int) -> set[tuple[str, str]]:
    """Return ("brute force", user), ("spraying", ip) and ("break-in", user) alerts."""
    found = set()
    failures = []  # (time, user, ip) of each failed login so far
    for line in lines:
        # TODO: read the line, skipping bad ones
        # TODO: if it's a failure, remember it, then check for brute force and spraying
        # TODO: if it's a login_ok, check the recent failures for this user and address
        pass
    return found


if __name__ == "__main__":
    log = [json.dumps({"time": t, "event": "login_failed", "user": "amina", "ip": "192.0.2.7"}) for t in (0, 10, 20)]
    print(alerts(log, threshold=3, window=60))
