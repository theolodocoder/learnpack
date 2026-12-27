from datetime import date

from solution import patch_queue

TODAY = date(2026, 12, 27)


def finding(id, month, day, days):
    return {"id": id, "found": date(2026, month, day), "days": days}


def check(findings, want):
    got = patch_queue(findings, TODAY)
    assert got == want, f"want {want}, got {got}"


def test_earliest_due_date_comes_first():
    # A short deadline found late can be due after a long one found early.
    check([finding("NEW", 12, 26, 14), finding("OLD", 11, 1, 60)], ["OLD due 4d", "NEW due 13d"])


def test_overdue_items_are_at_the_top():
    check([finding("A", 12, 25, 3), finding("B", 12, 20, 3), finding("C", 12, 1, 14)],
          ["C overdue 12d", "B overdue 4d", "A due 1d"])


def test_due_today_is_not_overdue():
    check([finding("A", 12, 24, 3)], ["A due 0d"])


def test_no_deadline_goes_last_in_the_order_given():
    check([finding("Z", 12, 1, None), finding("B", 12, 1, 60), finding("A", 12, 1, None)],
          ["B due 34d", "Z next upgrade", "A next upgrade"])


def test_ties_keep_the_order_given():
    check([finding("Z", 12, 20, 14), finding("A", 12, 20, 14)], ["Z due 7d", "A due 7d"])
    check([], [])
