from math import isclose

from solution import drain_time


def test_only_spare_capacity_reduces_the_backlog():
    got = drain_time(600, 10, 40)
    assert isclose(got, 20), f"30 spare per second clears 600 jobs in 20 seconds, got {got}"


def test_a_one_hour_outage_at_half_capacity_takes_another_hour():
    backlog = 50 * 3600   # 50 jobs a second arrived for an hour
    got = drain_time(backlog, 50, 100)
    assert isclose(got, 3600), f"Expected 3,600 seconds, got {got}"


def test_never_drains_when_capacity_does_not_exceed_arrivals():
    assert drain_time(600, 40, 40) is None, "Equal rates keep the backlog the same size for ever"
    assert drain_time(600, 50, 40) is None, "More arrives than can be done, so the backlog grows"


def test_an_empty_backlog_takes_no_time():
    got = drain_time(0, 40, 40)
    assert got == 0.0, f"Nothing is waiting, so the answer is 0.0, got {got}"
