def review_requirements(reqs: list[dict]) -> list[str]:
    """Return the ids of quality targets that cannot be tested, in input order."""
    # TODO: check that metric and unit are non-blank text
    # TODO: check that target is a number (0 is allowed)
    return []


print(review_requirements([
    {"id": "search", "metric": "p95 latency", "target": 500, "unit": "ms"},
    {"id": "speed", "metric": "page load", "target": "fast", "unit": "ms"},
]))   # want ['speed']
