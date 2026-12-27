def parse_price(text):
    """Turn "$35", "35.50" or "$1,299.50" into whole cents."""
    dollars, _, cents = text.strip().lstrip("$").replace(",", "").partition(".")
    return int(dollars) * 100 + int(cents.ljust(2, "0"))


def cart_total(prices):
    return sum(parse_price(price) for price in prices)


def deposit(price):
    return parse_price(price) * 20 // 100


def price_label(price):
    return f"{parse_price(price)} cents"
