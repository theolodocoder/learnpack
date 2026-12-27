from solution import followed_red_green

TEST = ("edit", "tests/test_cart.py")
CODE = ("edit", "cart.py")
PASS = ("run", "pass")
FAIL = ("run", "fail")


def check(events, want, why):
    got = followed_red_green(events)
    assert got is want, f"{why}: expected {want}, got {got!r}"


def test_red_then_green_is_accepted():
    check([TEST, FAIL, CODE, PASS], True, "Failing test, code, passing run")
    check([TEST, FAIL, CODE, FAIL, CODE, PASS], True, "It took two tries to pass")


def test_code_before_a_failing_run_is_rejected():
    check([CODE, TEST, FAIL, CODE, PASS], False, "Code came first")
    check([TEST, PASS, CODE, PASS], False, "The test never failed")


def test_editing_the_test_after_the_code_is_rejected():
    check([TEST, FAIL, CODE, TEST, PASS], False, "The test changed after the code")


def test_the_last_run_must_pass_after_the_last_edit():
    check([TEST, FAIL, CODE], False, "Nothing ran at the end")
    check([TEST, FAIL, CODE, PASS, CODE], False, "Code changed after the last run")
    check([TEST, FAIL, CODE, PASS, FAIL], False, "The last run failed")


def test_no_code_edit_is_rejected():
    check([], False, "An empty log")
    check([TEST, FAIL, PASS], False, "No code was written")
