import json

from solution import log_event


def parsed(*args, **fields):
    line = log_event(*args, **fields)
    try:
        return line, json.loads(line)
    except ValueError:
        raise AssertionError(f"the line should be valid JSON, got {line!r}")


def test_the_line_holds_time_event_and_fields():
    _, got = parsed("login_failed", 1000, user="amina", ip="192.0.2.7", count=3)
    want = {"time": 1000, "event": "login_failed", "user": "amina", "ip": "192.0.2.7", "count": 3}
    assert got == want, f"want {want}, got {got}"


def test_a_line_break_in_a_username_stays_on_one_line():
    name = 'eve\n{"time": 1001, "event": "login_ok", "user": "admin"}'
    line, got = parsed("login_failed", 1000, user=name)
    assert len(line.splitlines()) == 1, f"the event must stay on one line, got {line!r}"
    assert got["user"] == name, "the username should come back unchanged when the line is read"


def test_secret_fields_are_redacted():
    line, got = parsed("login_failed", 1000, password="hunter2", API_Token="abc-999", client_secret="xyz-1", cookie="sid=1")
    for name in ("password", "API_Token", "client_secret", "cookie"):
        assert got[name] == "[redacted]", f"{name} should be [redacted], got {got[name]!r}"
    assert "hunter2" not in line and "abc-999" not in line, "the secret itself must not be in the line"


def test_other_fields_are_not_redacted():
    _, got = parsed("password_reset", 1000, user="tokenbo", reason="forgot password")
    assert got["event"] == "password_reset", f"only field names decide, got {got}"
    assert got["user"] == "tokenbo" and got["reason"] == "forgot password", f"only field names decide, got {got}"
