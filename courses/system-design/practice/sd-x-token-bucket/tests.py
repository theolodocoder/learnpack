from math import isclose

from solution import TokenBucket


class Clock:
    now = 50

    def __call__(self):
        return self.now


def passed(bucket, times):
    return [bucket.allow()[0] for _ in range(times)]


def test_a_burst_up_to_the_capacity_passes():
    got = passed(TokenBucket(1, 3, Clock()), 5)
    assert got == [True, True, True, False, False], f"A bucket of 3 lets 3 through at once, got {got}"


def test_tokens_come_back_at_the_rate():
    clock = Clock()
    bucket = TokenBucket(2, 4, clock)
    passed(bucket, 4)
    clock.now += 1
    got = passed(bucket, 3)
    assert got == [True, True, False], f"One second at 2 per second gives 2 tokens, got {got}"


def test_a_quiet_client_does_not_save_up_more_than_the_capacity():
    clock = Clock()
    bucket = TokenBucket(5, 2, clock)
    clock.now += 3600
    got = passed(bucket, 4)
    assert got == [True, True, False, False], f"After a quiet hour the bucket still holds only 2, got {got}"


def test_the_retry_hint_is_exact():
    clock = Clock()
    bucket = TokenBucket(0.5, 1, clock)
    assert bucket.allow() == (True, 0.0), "The first request should pass with a wait of 0.0"
    ok, wait = bucket.allow()
    assert ok is False and isclose(wait, 2), f"At 0.5 tokens a second a full token takes 2 seconds, got {(ok, wait)}"
    clock.now += 0.5
    ok, wait = bucket.allow()
    assert ok is False and isclose(wait, 1.5), f"Half a second later, 1.5 seconds are left, got {(ok, wait)}"
    clock.now += 1.5
    assert bucket.allow()[0] is True, "After waiting as long as the hint said, the request should pass"
