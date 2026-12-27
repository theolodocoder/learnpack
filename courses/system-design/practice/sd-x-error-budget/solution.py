def budget_left(slo, total, failed) -> float:
    """How many more requests may fail. Negative when overspent."""
    return (1 - slo) * total - failed


def burn_rate(slo, total, failed) -> float:
    """Actual failure share divided by the allowed share. 0.0 with no traffic."""
    if total == 0:
        return 0.0
    return (failed / total) / (1 - slo)
