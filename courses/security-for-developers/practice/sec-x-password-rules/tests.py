from solution import password_problems

BLOCKLIST = {"password", "iloveyou", "qwertyuiopasdfgh"}


def check(password, want, username="wanjiru", mfa=False):
    got = password_problems(password, username, BLOCKLIST, mfa)
    assert got == want, f"{password!r} with has_mfa={mfa}: want {want}, got {got}"


def test_a_long_lowercase_phrase_is_fine():
    check("four goats cross the road", [])


def test_a_very_long_password_is_fine():
    check("rice and beans " * 8, [])


def test_the_minimum_length_depends_on_mfa():
    check("a" * 14, ["too short"])
    check("a" * 15, [])
    check("a" * 7, ["too short"], mfa=True)
    check("a" * 8, [], mfa=True)


def test_common_passwords_are_rejected_in_any_case():
    check("QwertyuiopAsdfgh", ["too common"])
    check("Password", ["too short", "too common"])


def test_the_username_may_not_appear_in_the_password():
    check("my name is Wanjiru ok", ["contains username"])
    check("four goats cross the road", [], username="")
