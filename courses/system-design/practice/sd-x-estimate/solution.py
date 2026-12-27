SECONDS_PER_DAY = 86_400
BYTES_PER_GB = 1_000_000_000


def estimate(daily_requests, peak_factor, bytes_per_row, rows_per_day, retention_days) -> dict:
    """Average and peak requests per second, and storage in GB (1 GB = 10**9 bytes)."""
    avg_rps = daily_requests / SECONDS_PER_DAY
    return {
        "avg_rps": avg_rps,
        "peak_rps": avg_rps * peak_factor,
        "storage_gb": bytes_per_row * rows_per_day * retention_days / BYTES_PER_GB,
    }
