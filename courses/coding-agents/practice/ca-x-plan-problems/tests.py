from solution import plan_problems


def step(id, files=("a.py",), check="pytest", depends_on=()):
    return {"id": id, "files": list(files), "check": check, "depends_on": list(depends_on)}


def check(steps, want):
    got = plan_problems(steps)
    assert got == want, f"Expected {want}, got {got}"


def test_a_clean_plan_has_no_problems():
    check([step("parse"), step("page", files=["a", "b", "c"], depends_on=["parse"])], [])


def test_flags_a_step_with_no_check():
    check([step("parse", check="")], [("parse", "no check")])


def test_flags_more_than_three_files():
    check([step("parse", files=["a", "b", "c", "d"])], [("parse", "too many files")])


def test_flags_later_unknown_and_own_ids_once_per_step():
    check(
        [step("page", depends_on=["parse", "ghost"]), step("parse"), step("loop", depends_on=["loop"])],
        [("page", "wrong order"), ("loop", "wrong order")],
    )


def test_one_step_can_have_every_problem():
    check(
        [step("big", files=["a", "b", "c", "d"], check="", depends_on=["ghost"])],
        [("big", "no check"), ("big", "too many files"), ("big", "wrong order")],
    )
