from solution import pr_problems


def check(want, lines=50, kinds=("behaviour", "tests"), evidence="pytest: 14 passed", limit=300):
    pr = {"lines_changed": lines, "kinds": list(kinds), "evidence": evidence}
    got = pr_problems(pr, limit)
    assert got == want, f"{pr} with a limit of {limit}: expected {want}, got {got}"


def test_a_clean_pr_has_no_problems():
    check([])


def test_the_size_limit_itself_is_allowed():
    check([], lines=300)
    check(["too big"], lines=301)
    check(["too big"], lines=50, limit=40)


def test_flags_refactor_mixed_with_behaviour():
    check(["mixed refactor and behaviour"], kinds=["refactor", "behaviour", "tests"])


def test_docs_and_refactors_need_no_new_tests():
    check([], kinds=["docs"], evidence="Previewed the page")
    check([], kinds=["refactor"])


def test_problems_come_back_in_a_fixed_order():
    check(
        ["too big", "mixed refactor and behaviour", "no tests", "no evidence"],
        lines=900,
        kinds=["behaviour", "refactor"],
        evidence="  ",
    )
