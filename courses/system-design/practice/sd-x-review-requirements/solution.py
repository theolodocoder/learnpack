def review_requirements(reqs: list[dict]) -> list[str]:
    """Return the ids of quality targets that cannot be tested, in input order."""

    def has_text(value) -> bool:
        return isinstance(value, str) and value.strip() != ""

    def testable(req: dict) -> bool:
        return (
            has_text(req.get("metric"))
            and has_text(req.get("unit"))
            and isinstance(req.get("target"), (int, float))   # a number, and 0 counts
        )

    return [req["id"] for req in reqs if not testable(req)]
