import json
from math import ceil


def summarize(log_lines) -> dict:
    """p50, p95, p99 (nearest rank), error rate and number of unusable lines."""
    times, errors, bad = [], 0, 0
    for line in log_lines:
        try:
            entry = json.loads(line)
            ms, status = entry["ms"], entry["status"]
        except (ValueError, KeyError, TypeError):   # not JSON, a field missing, not an object
            bad += 1
            continue
        times.append(ms)
        errors += status >= 500
    times.sort()

    def percentile(p):
        return times[ceil(p * len(times) / 100) - 1] if times else None

    return {
        "p50": percentile(50),
        "p95": percentile(95),
        "p99": percentile(99),
        "error_rate": errors / len(times) if times else 0.0,
        "bad_lines": bad,
    }
