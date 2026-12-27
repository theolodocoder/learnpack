# Work out the monthly cost of an AI feature

Write `monthly_cost(requests_per_day, in_tokens, out_tokens, in_price, out_price, cache_hit_rate=0.0) -> float`. It returns the cost of a month in dollars.

- `in_tokens` and `out_tokens`: average tokens per request. A token is a piece of text, often a few characters.
- `in_price` and `out_price`: dollars per **1,000,000 tokens**.
- `cache_hit_rate`: the share of requests, from 0 to 1, answered from your own saved answers. Those skip the AI call and cost nothing.
- A month is **30 days**. Do not round.

```python
monthly_cost(10_000, 2_000, 300, 1.00, 5.00)         # 1050.0
monthly_cost(10_000, 2_000, 300, 1.00, 5.00, 0.8)    # 210.0
```

The prices are round examples, not any provider's real prices.
