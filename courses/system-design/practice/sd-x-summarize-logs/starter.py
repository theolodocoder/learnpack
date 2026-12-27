def summarize(log_lines) -> dict:
    """p50, p95, p99 (nearest rank), error rate and number of unusable lines."""
    # TODO: parse each line, counting the bad ones
    # TODO: sort the times and pick the percentiles
    return {"p50": None, "p95": None, "p99": None, "error_rate": 0.0, "bad_lines": 0}


print(summarize(['{"ms": 50, "status": 201}', '{"ms": 90, "status": 503}', "oops"]))
# want {'p50': 50, 'p95': 90, 'p99': 90, 'error_rate': 0.5, 'bad_lines': 1}
