import json
from math import isclose

from solution import summarize


def lines(times, status=200):
    return [json.dumps({"path": "/bookings", "ms": ms, "status": status}) for ms in times]


def test_a_slow_tail_shows_up_in_p99():
    got = summarize(lines([1000] * 5 + [50] * 95))
    want = (50, 50, 1000)
    assert (got["p50"], got["p95"], got["p99"]) == want, f"Expected p50, p95, p99 = {want}, got {got}"


def test_percentiles_use_nearest_rank():
    got = summarize(lines([100, 90, 80, 70, 60, 50, 40, 30, 20, 10]))
    assert got["p50"] == 50, f"Position ceil(0.5 x 10) = 5 holds 50, got {got['p50']}"
    assert got["p95"] == 100, f"Position ceil(0.95 x 10) = 10 holds 100, got {got['p95']}"


def test_one_line_is_enough():
    got = summarize(lines([80]))
    want = {"p50": 80, "p95": 80, "p99": 80, "error_rate": 0.0, "bad_lines": 0}
    assert got == want, f"Expected {want}, got {got}"


def test_only_5xx_counts_as_an_error():
    got = summarize(lines([50] * 7, 200) + lines([50] * 2, 404) + lines([50], 500))
    assert isclose(got["error_rate"], 0.1), f"1 of 10 requests failed on our side, got {got['error_rate']}"


def test_bad_lines_are_counted_and_left_out():
    bad = ["oops", "", '{"ms": 9999}', '{"status": 500}', "[1, 2]", "42"]
    got = summarize(bad + lines([50, 70], 500))
    want = {"p50": 50, "p95": 70, "p99": 70, "error_rate": 1.0, "bad_lines": 6}
    assert got == want, f"Expected {want}, got {got}"


def test_no_good_lines_gives_no_percentiles():
    for given, bad in ([], 0), (["oops"], 1):
        got = summarize(given)
        want = {"p50": None, "p95": None, "p99": None, "error_rate": 0.0, "bad_lines": bad}
        assert got == want, f"For {given} expected {want}, got {got}"
