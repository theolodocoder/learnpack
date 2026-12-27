from solution import cart_total, deposit, parse_price, price_label


def attempt(fn, *args):
    try:
        return fn(*args)
    except ValueError as error:
        return f"ValueError: {error}"


def check(fn, arg, want):
    got = attempt(fn, arg)
    assert got == want, f"{fn.__name__}({arg!r}): expected {want!r}, got {got!r}"


def test_parse_price_accepts_commas():
    check(parse_price, "$1,299.50", 129950)
    check(parse_price, "$1,000,000", 100000000)


def test_every_caller_accepts_commas():
    check(cart_total, ["$1,299.50", "$35"], 133450)
    check(deposit, "$1,299.50", 25990)
    check(price_label, "$1,299.50", "129950 cents")


def test_plain_prices_still_work():
    check(parse_price, "$35", 3500)
    check(parse_price, "35.5", 3550)
    check(deposit, "$35", 700)
