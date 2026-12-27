from math import isclose

from solution import budget_left, burn_rate


def test_budget_left_after_some_failures():
    got = budget_left(0.999, 1_000_000, 400)
    assert isclose(got, 600, abs_tol=0.01), f"0.1% of 1,000,000 is 1,000, minus 400 is 600, got {got}"


def test_an_overspent_budget_is_negative():
    got = budget_left(0.99, 10_000, 150)
    assert isclose(got, -50, abs_tol=0.01), f"100 failures allowed and 150 used leaves -50, got {got}"


def test_burn_rate_compares_failures_with_the_allowed_share():
    got = burn_rate(0.999, 1_000_000, 400)
    assert isclose(got, 0.4, rel_tol=1e-6), f"0.04% failing with 0.1% allowed is 0.4, got {got}"
    got = burn_rate(0.99, 1_000, 100)
    assert isclose(got, 10, rel_tol=1e-6), f"10% failing with 1% allowed burns 10 times too fast, got {got}"


def test_no_traffic_is_safe():
    assert budget_left(0.999, 0, 0) == 0, "With no requests there is no budget and none is spent"
    assert burn_rate(0.999, 0, 0) == 0.0, "With no requests the burn rate should be 0.0, not an error"
