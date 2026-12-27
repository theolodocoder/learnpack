from solution import choose_mode


def task(learning=False, blast_radius="low", can_verify=True):
    return {"learning": learning, "blast_radius": blast_radius, "can_verify": can_verify}


def test_learning_is_always_by_hand():
    for risk in ("low", "high"):
        for check in (True, False):
            got = choose_mode(task(True, risk, check))
            assert got == "by_hand", f"learning=True, {risk} risk, can_verify={check}: expected by_hand, got {got!r}"


def test_high_risk_is_paired_even_when_checkable():
    got = choose_mode(task(blast_radius="high", can_verify=True))
    assert got == "pair", f"High blast radius needs you close by, got {got!r}"


def test_low_risk_and_checkable_is_delegated():
    got = choose_mode(task())
    assert got == "delegate", f"Low risk and easy to check is the best case for an agent, got {got!r}"


def test_low_risk_but_uncheckable_is_paired():
    got = choose_mode(task(can_verify=False))
    assert got == "pair", f"If you can't check it, don't walk away from it, got {got!r}"
