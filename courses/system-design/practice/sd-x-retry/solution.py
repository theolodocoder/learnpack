class TemporaryError(Exception):
    """A failure that may go away if we try again."""


def call_with_retry(fn, *, attempts, base, cap, deadline, clock, sleep, rng):
    """Call fn, retrying TemporaryError with capped exponential backoff and full jitter."""
    for n in range(attempts):
        try:
            return fn()
        except TemporaryError:
            if n == attempts - 1:
                raise                    # out of attempts
            wait = rng.uniform(0, min(cap, base * 2**n))
            if clock() + wait > deadline:
                raise                    # no time left for another try
            sleep(wait)
