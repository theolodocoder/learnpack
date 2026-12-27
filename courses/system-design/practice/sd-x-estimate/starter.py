def estimate(daily_requests, peak_factor, bytes_per_row, rows_per_day, retention_days) -> dict:
    """Average and peak requests per second, and storage in GB (1 GB = 10**9 bytes)."""
    # TODO: work out the three numbers
    return {"avg_rps": 0.0, "peak_rps": 0.0, "storage_gb": 0.0}


print(estimate(864_000, 5, 500, 20_000, 365))
# want {'avg_rps': 10.0, 'peak_rps': 50.0, 'storage_gb': 3.65}
