def risky_flows(trust: dict[str, int], flows: list[dict]) -> list[str]:
    """Return names of flows that go up in trust without both "authn" and "validate"."""
    # TODO: keep only flows that go from lower to higher trust
    # TODO: of those, keep the ones missing "authn" or "validate"
    return [flow["name"] for flow in flows]


if __name__ == "__main__":
    trust = {"browser": 0, "app": 5}
    flows = [{"name": "show invoice", "from": "app", "to": "browser", "checks": []}]
    print(risky_flows(trust, flows))  # want []
