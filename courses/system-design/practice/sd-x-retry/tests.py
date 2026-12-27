from solution import TemporaryError, call_with_retry


class World:
    """A fake clock, sleep and random source. uniform() records its limits and returns the top one."""

    def __init__(self, outcomes, call_takes=0):
        self.now, self.sleeps, self.limits, self.calls = 0, [], [], 0
        self.outcomes, self.call_takes = list(outcomes), call_takes

    def fn(self):
        self.calls += 1
        self.now += self.call_takes
        outcome = self.outcomes.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    def sleep(self, seconds):
        self.sleeps.append(seconds)
        self.now += seconds

    def uniform(self, low, high):
        self.limits.append((low, high))
        return high

    def run(self, attempts=5, base=1, cap=100, deadline=1000):
        return call_with_retry(self.fn, attempts=attempts, base=base, cap=cap, deadline=deadline,
                               clock=lambda: self.now, sleep=self.sleep, rng=self)


def fails(count):
    return [TemporaryError(f"failure {i + 1}") for i in range(count)]


def error_from(world, **options):
    try:
        world.run(**options)
    except Exception as error:
        return error
    raise AssertionError("Expected an exception, but the call returned normally")


def test_a_temporary_failure_is_retried_until_it_works():
    w = World([*fails(2), "paid"])
    assert w.run() == "paid", "The third call succeeds, so its result should be returned"
    assert w.calls == 3, f"Expected 3 calls, got {w.calls}"


def test_a_permanent_error_is_not_retried():
    w = World([ValueError("card number is wrong"), "paid"])
    error = error_from(w)
    assert isinstance(error, ValueError), f"The ValueError should reach the caller, got {error!r}"
    assert w.calls == 1 and w.sleeps == [], "Do not wait or retry after a permanent error"


def test_waits_double_and_stop_growing_at_the_cap():
    w = World([*fails(4), "paid"])
    w.run(base=1, cap=5)
    want = [(0, 1), (0, 2), (0, 4), (0, 5)]
    assert w.limits == want, f"Expected rng.uniform calls {want}, got {w.limits}"
    assert w.sleeps == [1, 2, 4, 5], f"Sleep for exactly what rng.uniform returned, got {w.sleeps}"


def test_the_last_error_is_raised_when_attempts_run_out():
    w = World(fails(3))
    error = error_from(w, attempts=3)
    assert str(error) == "failure 3", f"Expected the last error, 'failure 3', got {error!r}"
    assert (w.calls, len(w.sleeps)) == (3, 2), f"Expected 3 calls and 2 sleeps, got {(w.calls, len(w.sleeps))}"


def test_it_never_sleeps_past_the_deadline():
    w = World(fails(5), call_takes=4)
    error = error_from(w, base=2, deadline=11)
    # The first call ends at 4 and a 2 s wait ends at 6. The second ends at 10, and 10 + 4 is past 11.
    assert w.sleeps == [2], f"Only the first wait fits before the deadline, but it slept {w.sleeps}"
    assert str(error) == "failure 2", f"Expected the last error, 'failure 2', got {error!r}"


def test_a_wait_that_ends_exactly_at_the_deadline_is_allowed():
    w = World([*fails(1), "paid"])
    assert w.run(base=3, deadline=3) == "paid", "0 + 3 is not later than 3, so the retry should happen"
