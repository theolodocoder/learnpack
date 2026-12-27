import json

from solution import alerts

HOME, EVIL = "192.0.2.7", "198.51.100.23"


def line(time, event, user, ip=HOME):
    return json.dumps({"time": time, "event": event, "user": user, "ip": ip})


def check(lines, want):
    got = alerts(lines, threshold=3, window=60)
    assert got == want, f"want {want or 'no alerts'}, got {got}"


def test_many_failures_on_one_account_is_brute_force():
    check([line(0, "login_failed", "amina", "192.0.2.1"), line(30, "login_failed", "amina", "192.0.2.2"),
           line(60, "login_failed", "amina", "192.0.2.3")], {("brute force", "amina")})


def test_one_address_trying_many_accounts_is_spraying():
    check([line(i, "login_failed", user, EVIL) for i, user in enumerate(["amina", "tunde", "kofi"])],
          {("spraying", EVIL)})


def test_success_after_failures_is_a_break_in():
    log = [line(t, "login_failed", "amina", EVIL) for t in (0, 1, 2)] + [line(3, "login_ok", "amina", EVIL)]
    check(log, {("brute force", "amina"), ("break-in", "amina")})


def test_success_after_spraying_is_a_break_in():
    log = [line(i, "login_failed", user, EVIL) for i, user in enumerate(["amina", "tunde", "kofi"])]
    log += [line(5, "login_ok", "maria", EVIL), line(6, "login_ok", "daniel", HOME)]
    check(log, {("spraying", EVIL), ("break-in", "maria")})


def test_a_slow_honest_user_is_not_flagged():
    log = [line(t, "login_failed", "amina") for t in (0, 100, 200, 300)] + [line(310, "login_ok", "amina")]
    check(log, set())
    check([line(0, "login_failed", "tunde"), line(5, "login_failed", "tunde"), line(9, "login_ok", "tunde")], set())


def test_bad_lines_are_skipped():
    log = ["", "not json", "[1, 2]", '"text"', "null", '{"time": 1, "event": "login_failed"}', line(2, "page_view", "amina")]
    log += [line(t, "login_failed", "amina") for t in (3, 4, 5)]
    check(log, {("brute force", "amina")})
