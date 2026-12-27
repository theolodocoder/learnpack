from solution import RetryBudget


class Clock:
    now = 100

    def __call__(self):
        return self.now


def spend(budget, times):
    return [budget.try_spend() for _ in range(times)]


def test_starts_full_and_runs_out():
    got = spend(RetryBudget(3, 1, Clock()), 5)
    assert got == [True, True, True, False, False], f"A budget of 3 allows 3 retries, got {got}"


def test_refills_with_time():
    clock = Clock()
    budget = RetryBudget(2, 0.5, clock)
    spend(budget, 2)
    clock.now += 2
    got = spend(budget, 2)
    assert got == [True, False], f"2 seconds at 0.5 per second gives back one retry, got {got}"


def test_part_of_a_retry_is_kept_for_later():
    clock = Clock()
    budget = RetryBudget(1, 0.5, clock)
    spend(budget, 1)
    clock.now += 1
    assert budget.try_spend() is False, "Only half a retry is back after 1 second"
    clock.now += 1
    assert budget.try_spend() is True, "The two halves add up to one retry. A refused call must not lose them"


def test_never_holds_more_than_its_capacity():
    clock = Clock()
    budget = RetryBudget(2, 1, clock)
    clock.now += 3600
    got = spend(budget, 4)
    assert got == [True, True, False, False], f"After a quiet hour the budget is still only 2, got {got}"
