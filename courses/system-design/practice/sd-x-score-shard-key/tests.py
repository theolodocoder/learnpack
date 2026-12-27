from math import isclose

from solution import score_key

QUERIES = [
    {"name": "organiser dashboard", "filters": ["organiser_id"]},
    {"name": "event bookings", "filters": ["organiser_id", "event_id"]},
    {"name": "daily report", "filters": ["day"]},
]


def booking(organiser):
    return {"organiser_id": organiser, "event_id": organiser * 10, "day": "2026-12-27"}


def test_a_date_key_puts_todays_bookings_on_one_shard():
    got = score_key([booking(i) for i in range(1000)], QUERIES, "day", 4)["largest_share"]
    assert got == 1.0, f"Every booking has the same day, so one shard gets all of them, got {got}"


def test_a_key_with_many_values_spreads_the_rows():
    got = score_key([booking(i) for i in range(1000)], QUERIES, "organiser_id", 4)["largest_share"]
    assert 0.25 <= got < 0.30, f"1,000 organisers over 4 shards should give about 0.25, got {got}"


def test_one_huge_organiser_is_visible():
    rows = [booking(1)] * 700 + [booking(i) for i in range(2, 302)]
    got = score_key(rows, QUERIES, "organiser_id", 4)["largest_share"]
    assert got >= 0.7, f"Organiser 1 has 70% of the rows and stays on one shard, so expected at least 0.7, got {got}"


def test_queries_that_filter_by_the_key_stay_on_one_shard():
    got = score_key([booking(1)], QUERIES, "organiser_id", 4)["single_shard_queries"]
    want = ["organiser dashboard", "event bookings"]
    assert got == want, f"Expected {want}, got {got}"


def test_no_rows_is_safe():
    got = score_key([], QUERIES, "day", 4)
    want = {"largest_share": 0.0, "single_shard_queries": ["daily report"]}
    assert got == want, f"Expected {want}, got {got}"
