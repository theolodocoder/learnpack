import json

HIDE = ("password", "token", "secret", "cookie")


def log_event(event: str, now: float, **fields) -> str:
    """Return the event as one line of JSON, with secret fields redacted."""
    # TODO: a line break in a value can fake a second log line here. Use JSON.
    # TODO: replace the value of any field whose name contains a word in HIDE
    return f"{now} {event} " + " ".join(f"{k}={v}" for k, v in fields.items())


if __name__ == "__main__":
    print(log_event("login_failed", 1000, user="eve\n1001 login_ok user=admin"))
