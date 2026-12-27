from solution import config_problems

CLEAN = {
    "debug": False,
    "admin_password": "seven-tall-palm-trees",
    "cors_origins": ["https://kasuwa.example"],
    "cors_credentials": True,
    "cookie_secure": True,
    "cookie_httponly": True,
}


def check(changes, want, drop=()):
    config = {k: v for k, v in {**CLEAN, **changes}.items() if k not in drop}
    got = config_problems(config)
    assert got == want, f"with {changes or drop}: want {want}, got {got}"


def test_a_clean_config_has_no_problems():
    check({}, [])


def test_flags_debug_and_default_passwords():
    check({"debug": True}, ["debug is on"])
    for password in ("", "Admin", "changeme"):
        check({"admin_password": password}, ["default admin password"])


def test_any_origin_is_a_problem_only_with_credentials():
    check({"cors_origins": ["*"]}, ["cors allows any origin with credentials"])
    check({"cors_origins": ["*"], "cors_credentials": False}, [])


def test_flags_insecure_or_missing_cookie_settings():
    check({"cookie_secure": False}, ["insecure cookies"])
    check({"cookie_httponly": False}, ["insecure cookies"])
    check({}, ["insecure cookies"], drop=("cookie_httponly",))


def test_reports_everything_in_order():
    check({"debug": True, "admin_password": "123456", "cors_origins": ["*"], "cookie_secure": False},
          ["debug is on", "default admin password", "cors allows any origin with credentials", "insecure cookies"])
