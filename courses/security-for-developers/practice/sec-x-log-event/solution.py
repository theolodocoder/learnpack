import json

HIDE = ("password", "token", "secret", "cookie")


def log_event(event: str, now: float, **fields) -> str:
    """Return the event as one line of JSON, with secret fields redacted."""
    safe = {
        name: "[redacted]" if any(word in name.lower() for word in HIDE) else value
        for name, value in fields.items()
    }
    return json.dumps({"time": now, "event": event, **safe})
