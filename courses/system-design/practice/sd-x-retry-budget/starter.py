class RetryBudget:
    """A shared limit on retries that refills over time."""

    def __init__(self, capacity, refill_per_s, clock):
        self.capacity = capacity
        self.refill_per_s = refill_per_s
        self.clock = clock
        # TODO: remember how much is left, and when you last worked it out

    def try_spend(self) -> bool:
        """Use one retry if there is one."""
        # TODO: add what came back since last time, then try to use one
        return None


budget = RetryBudget(capacity=2, refill_per_s=0.5, clock=lambda: 0)
print([budget.try_spend() for _ in range(3)])   # want [True, True, False]
