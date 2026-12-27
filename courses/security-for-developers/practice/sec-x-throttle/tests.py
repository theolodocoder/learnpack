from solution import Throttle


def with_failures(account, times, limit=3, window=60):
    throttle = Throttle(limit, window)
    for t in times:
        throttle.fail(account, t)
    return throttle


def test_blocks_once_the_limit_is_reached():
    throttle = with_failures("amina", [0, 1])
    assert throttle.allowed("amina", 2) is True, "two failures are under the limit of 3"
    throttle.fail("amina", 2)
    assert throttle.allowed("amina", 3) is False, "three failures reach the limit of 3, so block"


def test_other_accounts_are_not_affected():
    throttle = with_failures("amina", [0, 1, 2])
    assert throttle.allowed("tunde", 3) is True, "tunde has no failures"


def test_opens_again_after_the_window():
    throttle = with_failures("amina", [0, 1, 2])
    assert throttle.allowed("amina", 59) is False, "at 59 seconds all three failures still count"
    assert throttle.allowed("amina", 60) is True, "at 60 seconds the first failure no longer counts"


def test_slow_failures_never_add_up():
    throttle = with_failures("amina", [0, 100, 200, 300])
    assert throttle.allowed("amina", 301) is True, "only one failure is recent, so allow"


def test_success_clears_the_failures():
    throttle = with_failures("amina", [0, 1])
    throttle.success("amina")
    throttle.fail("amina", 2)
    assert throttle.allowed("amina", 3) is True, "after a success, counting starts again from zero"
    throttle.success("someone new")  # must not raise
