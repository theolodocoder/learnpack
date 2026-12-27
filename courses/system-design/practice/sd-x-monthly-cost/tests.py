from math import isclose

from solution import monthly_cost


def test_a_known_total():
    got = monthly_cost(10_000, 2_000, 300, 1.00, 5.00)
    assert isclose(got, 1050), f"300,000 calls at $0.0035 each is $1,050, got {got}"


def test_prices_are_per_million_tokens():
    got = monthly_cost(1, 1_000_000, 0, 2.00, 10.00)
    assert isclose(got, 60), f"One call a day with a million input tokens at $2 is $60 a month, got {got}"


def test_input_and_output_have_their_own_prices():
    got = monthly_cost(1, 0, 1_000_000, 2.00, 10.00)
    assert isclose(got, 300), f"A million output tokens a day at $10 is $300 a month, got {got}"


def test_saved_answers_cost_nothing():
    got = monthly_cost(10_000, 2_000, 300, 1.00, 5.00, cache_hit_rate=0.8)
    assert isclose(got, 210), f"Only 20% of requests reach the AI, so expected $210, got {got}"
    got = monthly_cost(10_000, 2_000, 300, 1.00, 5.00, cache_hit_rate=1.0)
    assert isclose(got, 0, abs_tol=1e-9), f"With every answer saved the cost is 0, got {got}"
