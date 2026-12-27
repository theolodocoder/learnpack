import json


def alerts(lines: list[str], threshold: int, window: int) -> set[tuple[str, str]]:
    """Return ("brute force", user), ("spraying", ip) and ("break-in", user) alerts."""
    found = set()
    failures = []  # (time, user, ip) of each failed login so far
    for line in lines:
        try:
            entry = json.loads(line)
            time, event, user, ip = (entry[k] for k in ("time", "event", "user", "ip"))
        except (ValueError, KeyError, TypeError):  # not JSON, field missing, not an object
            continue
        if event == "login_failed":
            failures.append((time, user, ip))
        # ponytail: rescans all failures per line; use a queue per user and address for big logs
        recent = [f for f in failures if time - f[0] <= window]
        brute = sum(f[1] == user for f in recent) >= threshold
        spray = len({f[1] for f in recent if f[2] == ip}) >= threshold
        if event == "login_failed":
            if brute:
                found.add(("brute force", user))
            if spray:
                found.add(("spraying", ip))
        elif event == "login_ok" and (brute or spray):
            found.add(("break-in", user))
    return found
