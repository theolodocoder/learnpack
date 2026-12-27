from solution import is_allowed


def test_a_clear_yes_is_allowed():
    got = is_allowed(lambda user: True, "amina")
    assert got is True, f"the check said True, got {got!r}"


def test_a_clear_no_is_denied():
    got = is_allowed(lambda user: False, "amina")
    assert got is False, f"the check said False, got {got!r}"


def test_a_crashing_check_is_denied():
    for error in (TimeoutError("no answer"), KeyError("user"), ValueError("bad reply")):
        def check(user):
            raise error
        try:
            got = is_allowed(check, "amina")
        except Exception as e:
            raise AssertionError(f"catch the {type(e).__name__} and return False")
        assert got is False, f"the check raised {type(error).__name__}, so deny, got {got!r}"


def test_unclear_answers_are_denied():
    for answer in (None, "error", "True", 1, {"allowed": False}):
        got = is_allowed(lambda user: answer, "amina")
        assert got is False, f"the check returned {answer!r}, which isn't True, so deny, got {got!r}"


def test_the_check_gets_the_user_and_runs_once():
    calls = []
    is_allowed(lambda user: calls.append(user), "tunde")
    assert calls == ["tunde"], f"call check(user) exactly once, got calls {calls}"
