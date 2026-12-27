from solution import risky_packages

KNOWN = ["requests", "Flask", "typing-extensions"]


def check(old, new, want):
    got = risky_packages(old, new, KNOWN)
    assert got == want, f"old={old}, new={new}: expected {want}, got {got}"


def test_reports_only_newly_added_packages():
    check(["tablemagic"], ["tablemagic"], [])
    check([], [], [])


def test_capitals_and_separators_do_not_matter():
    check(["Table_Magic"], ["table-magic"], [])
    check([], ["flask", "typing_extensions"], [])


def test_suggests_the_name_you_probably_meant():
    check([], ["reqeusts"], [("reqeusts", "requests")])
    check([], ["flaskk"], [("flaskk", "Flask")])


def test_unknown_names_have_no_suggestion():
    check(["requests"], ["requests", "tablemagic"], [("tablemagic", None)])


def test_keeps_the_order_and_spelling_of_the_new_list():
    check([], ["Zebra_Tools", "Reqeusts"], [("Zebra_Tools", None), ("Reqeusts", "requests")])
