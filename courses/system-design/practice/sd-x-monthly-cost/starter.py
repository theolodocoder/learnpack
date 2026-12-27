def monthly_cost(requests_per_day, in_tokens, out_tokens, in_price, out_price, cache_hit_rate=0.0) -> float:
    """Dollars for 30 days. Prices are per million tokens."""
    # TODO: how many requests reach the AI in a month?
    # TODO: what does one of them cost?
    return 0.0


print(monthly_cost(10_000, 2_000, 300, 1.00, 5.00))   # want 1050.0
