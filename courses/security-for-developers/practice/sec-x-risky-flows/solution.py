NEEDED = {"authn", "validate"}


def risky_flows(trust: dict[str, int], flows: list[dict]) -> list[str]:
    """Return names of flows that go up in trust without both "authn" and "validate"."""
    return [
        flow["name"]
        for flow in flows
        if trust[flow["to"]] > trust[flow["from"]] and not NEEDED <= set(flow["checks"])
    ]
