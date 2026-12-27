import random


class TemporaryError(Exception):
    """A failure that may go away if we try again."""


def call_with_retry(fn, *, attempts, base, cap, deadline, clock, sleep, rng):
    """Call fn, retrying TemporaryError with capped exponential backoff and full jitter."""
    # TODO: loop up to `attempts` times, catching only TemporaryError
    # TODO: choose the wait, check the deadline, then sleep
    return fn()


print(call_with_retry(lambda: "paid", attempts=3, base=0.1, cap=2, deadline=5,
                      clock=lambda: 0, sleep=print, rng=random.Random(1)))   # paid
