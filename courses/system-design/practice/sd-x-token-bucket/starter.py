class TokenBucket:
    """Allows short bursts up to capacity and a steady rate after that."""

    def __init__(self, rate, capacity, clock):
        self.rate = rate
        self.capacity = capacity
        self.clock = clock
        # TODO: remember the tokens left, and when you last worked it out

    def allow(self):
        """(True, 0.0) if the request may pass, else (False, seconds to wait)."""
        # TODO: refill, then take a token or work out the wait
        return False, 0.0


bucket = TokenBucket(rate=2, capacity=3, clock=lambda: 0)
print([bucket.allow() for _ in range(4)])
# want [(True, 0.0), (True, 0.0), (True, 0.0), (False, 0.5)]
