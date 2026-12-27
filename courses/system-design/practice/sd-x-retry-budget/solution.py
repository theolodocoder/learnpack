class RetryBudget:
    """A shared limit on retries that refills over time."""

    def __init__(self, capacity, refill_per_s, clock):
        self.capacity = capacity
        self.refill_per_s = refill_per_s
        self.clock = clock
        self.available = capacity
        self.updated_at = clock()

    def try_spend(self) -> bool:
        """Use one retry if there is one."""
        now = self.clock()
        refill = (now - self.updated_at) * self.refill_per_s
        self.available = min(self.capacity, self.available + refill)
        self.updated_at = now
        if self.available < 1:
            return False
        self.available -= 1
        return True
