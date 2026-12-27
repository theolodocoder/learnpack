from solution import find_callers


def check(files, want):
    got = find_callers(files, "parse_price")
    assert got == want, f"Expected {want}, got {got}"


def test_finds_a_direct_call():
    check({"cart.py": "from pricing import parse_price\n\ntotal = parse_price('$5')\n"}, [("cart.py", 3)])


def test_finds_a_call_through_a_module():
    check({"cart.py": "import pricing\ntotal = pricing.parse_price('$5')\n"}, [("cart.py", 2)])


def test_ignores_definition_comments_strings_and_mentions():
    source = (
        "def parse_price(text):\n"
        "    # parse_price(text) returns cents\n"
        "    return 'parse_price(text)'\n"
        "alias = parse_price\n"
    )
    check({"pricing.py": source}, [])


def test_results_are_sorted_with_one_entry_per_line():
    check(
        {
            "z.py": "parse_price('1')\n",
            "a.py": "x = 1\nif parse_price('1') > parse_price('2'):\n    parse_price('3')\n",
        },
        [("a.py", 2), ("a.py", 3), ("z.py", 1)],
    )


def test_returns_an_empty_list_when_nothing_calls_it():
    check({"a.py": "print('hello')\n", "empty.py": ""}, [])
