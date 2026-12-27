from solution import risky_flows

TRUST = {"browser": 0, "partner": 2, "app": 5, "worker": 5, "database": 8}


def flow(name, src, dst, *checks):
    return {"name": name, "from": src, "to": dst, "checks": list(checks)}


def test_flags_a_flow_missing_either_check():
    flows = [
        flow("no checks", "browser", "app"),
        flow("only authn", "browser", "app", "authn"),
        flow("only validate", "partner", "app", "validate"),
    ]
    got = risky_flows(TRUST, flows)
    assert got == ["no checks", "only authn", "only validate"], f"all three miss a check, got {got}"


def test_a_flow_with_both_checks_is_safe():
    got = risky_flows(TRUST, [flow("create invoice", "browser", "app", "validate", "log", "authn")])
    assert got == [], f"both checks are there, so nothing is risky, got {got}"


def test_ignores_flows_going_down_or_level():
    flows = [flow("show page", "app", "browser"), flow("queue job", "app", "worker")]
    got = risky_flows(TRUST, flows)
    assert got == [], f"neither flow goes up in trust, got {got}"


def test_keeps_the_order_given():
    flows = [flow("z", "browser", "app"), flow("ok", "app", "browser"), flow("a", "app", "database")]
    got = risky_flows(TRUST, flows)
    assert got == ["z", "a"], f"keep the order of the flows list, got {got}"


def test_no_flows_gives_an_empty_list():
    got = risky_flows(TRUST, [])
    assert got == [], f"no flows means no risky flows, got {got}"
