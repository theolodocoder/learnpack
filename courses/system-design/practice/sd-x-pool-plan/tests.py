from math import isclose

from solution import pool_plan


def test_ten_connections_at_twenty_ms_give_five_hundred_queries_a_second():
    got = pool_plan(2, 5, 100, 10, 20)
    assert got["total"] == 10, f"2 servers x 5 connections is 10, got {got['total']}"
    assert isclose(got["max_qps"], 500), f"10 connections x 50 queries a second each is 500, got {got['max_qps']}"


def test_an_exact_fit_is_allowed():
    got = pool_plan(9, 10, 100, 10, 20)
    assert got["fits"] is True, "90 connections with 100 allowed and 10 reserved fits exactly"


def test_one_connection_too_many_does_not_fit():
    got = pool_plan(7, 13, 100, 10, 20)
    assert got["total"] == 91, f"7 x 13 is 91, got {got['total']}"
    assert got["fits"] is False, "91 is one more than the 90 you may use"


def test_slower_queries_lower_the_limit():
    got = pool_plan(20, 10, 100, 10, 80)
    assert got["fits"] is False, "200 connections do not fit in 90"
    assert isclose(got["max_qps"], 2500), f"200 connections x 12.5 queries a second each is 2,500, got {got['max_qps']}"
