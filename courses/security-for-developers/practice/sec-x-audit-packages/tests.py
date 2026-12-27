from solution import audit


def check(lines, advisories, want):
    got = audit(lines, advisories)
    assert got == want, f"for {lines}\nwant {want}\ngot  {got}"


def test_flags_unpinned_lines():
    check(["requests>=2.0.0", "rich", "httpx~=0.27.0", "flask==3.0.0"], {},
          [("requests", "unpinned"), ("rich", "unpinned"), ("httpx", "unpinned")])


def test_flags_versions_older_than_the_fix():
    advisories = {"flask": "3.0.2"}
    check(["flask==3.0.1"], advisories, [("flask", "vulnerable")])
    check(["flask==3.0.2"], advisories, [])
    check(["flask==3.1.0"], advisories, [])


def test_compares_versions_as_numbers():
    check(["pillow==1.9.0"], {"pillow": "1.10.0"}, [("pillow", "vulnerable")])
    check(["pillow==1.10.0"], {"pillow": "1.9.0"}, [])


def test_names_match_whatever_the_case_or_separator():
    check(["Flask_Login==0.5.0"], {"flask-login": "0.6.0"}, [("flask-login", "vulnerable")])
    check(["flask-login==0.5.0"], {"Flask_Login": "0.6.0"}, [("flask-login", "vulnerable")])


def test_skips_comments_and_blank_lines():
    lines = ["# web packages", "", "   ", "flask==3.0.0  # keep below 4", "# requests"]
    check(lines, {"flask": "2.0.0"}, [])
