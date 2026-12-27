from solution import load_config

ENV = {"DB_URL": "sqlite://shop", "API_KEY": "k-very-private", "BLANK": "", "SPACES": "   ", "HOME": "/home/amina"}


def message(required):
    try:
        got = load_config(ENV, required)
    except ValueError as e:
        return str(e)
    except Exception as e:
        raise AssertionError(f"{required} should raise ValueError, but it raised {type(e).__name__}")
    raise AssertionError(f"{required} should raise ValueError, got {got}")


def test_returns_only_the_required_settings():
    got = load_config(ENV, ["DB_URL", "API_KEY"])
    want = {"DB_URL": "sqlite://shop", "API_KEY": "k-very-private"}
    assert got == want, f"want {want}, got {got}"


def test_a_missing_setting_is_named():
    assert "MAIL_KEY" in message(["DB_URL", "MAIL_KEY"]), "the message should name MAIL_KEY"


def test_empty_and_blank_values_count_as_missing():
    assert "BLANK" in message(["BLANK"]), "an empty value counts as missing"
    assert "SPACES" in message(["SPACES"]), "a value of only spaces counts as missing"


def test_every_missing_setting_is_named():
    text = message(["MAIL_KEY", "DB_URL", "SMS_KEY"])
    assert "MAIL_KEY" in text and "SMS_KEY" in text, f"name both missing settings, got {text!r}"


def test_the_message_never_shows_values():
    text = message(["API_KEY", "MAIL_KEY"])
    for value in ("k-very-private", "sqlite://shop", "/home/amina"):
        assert value not in text, f"the message must not contain values from env, got {text!r}"
