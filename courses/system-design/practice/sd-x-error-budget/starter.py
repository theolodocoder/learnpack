def budget_left(slo, total, failed) -> float:
    """How many more requests may fail. Negative when overspent."""
    # TODO
    return -1.0


def burn_rate(slo, total, failed) -> float:
    """Actual failure share divided by the allowed share. 0.0 with no traffic."""
    # TODO
    return -1.0


print(budget_left(0.999, 1_000_000, 400))   # want about 600
print(burn_rate(0.999, 1_000_000, 400))     # want about 0.4
