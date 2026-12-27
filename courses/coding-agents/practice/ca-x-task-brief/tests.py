from solution import BRIEF


def correct(total, percent):
    return (total * (100 - percent) + 50) // 100


def percent_as_cents(total, percent):
    return 0 if percent == 100 else total - percent


def rounds_down(total, percent):
    return total * (100 - percent) // 100


def ignores_100(total, percent):
    return total if percent == 100 else correct(total, percent)


def failures(version):
    return [(args, want) for args, want in BRIEF["acceptance"] if version(*args) != want]


def test_every_example_is_right():
    assert BRIEF["acceptance"], "Add at least one example to acceptance"
    wrong = failures(correct)
    assert wrong == [], f"These examples expect the wrong answer: {wrong}"


def test_examples_catch_percent_taken_as_cents():
    assert failures(percent_as_cents), "Add an ordinary discount, such as 25% off 4000"


def test_examples_catch_rounding_down():
    assert failures(rounds_down), "Add an example whose exact answer ends in half a cent"


def test_examples_catch_a_broken_100_percent():
    assert failures(ignores_100), "Add an example with a 100% discount on a total above 0"


def test_goal_and_scope_are_filled_in():
    assert BRIEF["goal"].strip(), "Write a goal"
    assert 1 <= len(BRIEF["files_allowed"]) <= 3, "Name 1 to 3 files the agent may change"
    assert BRIEF["out_of_scope"], "Say at least one thing that is out of scope"
