from math import isclose

from solution import estimate


def test_average_requests_per_second():
    got = estimate(864_000, 5, 500, 20_000, 365)["avg_rps"]
    assert isclose(got, 10), f"864,000 requests / 86,400 seconds is 10 per second, got {got}"


def test_peak_is_the_average_times_the_peak_factor():
    got = estimate(864_000, 5, 500, 20_000, 365)["peak_rps"]
    assert isclose(got, 50), f"10 per second with a peak factor of 5 is 50, got {got}"


def test_storage_uses_a_billion_bytes_per_gb():
    got = estimate(864_000, 5, 500, 20_000, 365)["storage_gb"]
    assert isclose(got, 3.65), f"500 x 20,000 x 365 = 3,650,000,000 bytes = 3.65 GB, got {got}"


def test_a_million_requests_a_day_is_about_twelve_per_second():
    got = estimate(1_000_000, 10, 1, 1, 1)
    assert isclose(got["avg_rps"], 11.574, rel_tol=1e-3), f"Expected about 11.574 per second (no rounding), got {got['avg_rps']}"
    assert isclose(got["peak_rps"], 115.74, rel_tol=1e-3), f"Expected about 115.74 per second at peak, got {got['peak_rps']}"


def test_zero_traffic_is_zero_everywhere():
    got = estimate(0, 10, 500, 0, 365)
    assert got == {"avg_rps": 0, "peak_rps": 0, "storage_gb": 0}, f"No traffic and no rows should give zeros, got {got}"
