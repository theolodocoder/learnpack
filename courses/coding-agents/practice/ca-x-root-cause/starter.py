def parse_price(text):
    """Turn "$35" or "35.50" into whole cents."""
    dollars, _, cents = text.strip().lstrip("$").partition(".")
    return int(dollars) * 100 + int(cents.ljust(2, "0"))


def cart_total(prices):
    # The agent's patch: this caller works now, the other two don't.
    return sum(parse_price(price.replace(",", "")) for price in prices)


def deposit(price):
    return parse_price(price) * 20 // 100


def price_label(price):
    return f"{parse_price(price)} cents"


# TODO: fix the cause, then remove the patch
