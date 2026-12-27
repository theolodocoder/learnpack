def monthly_cost(requests_per_day, in_tokens, out_tokens, in_price, out_price, cache_hit_rate=0.0) -> float:
    """Dollars for 30 days. Prices are per million tokens."""
    calls = requests_per_day * 30 * (1 - cache_hit_rate)
    cost_per_call = (in_tokens * in_price + out_tokens * out_price) / 1_000_000
    return calls * cost_per_call
