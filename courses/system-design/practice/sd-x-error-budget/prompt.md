# Track an error budget

Seatly's target is that 99.9% of booking requests succeed over 30 days. Write two functions. In both, `slo` is a share such as `0.999` (always below 1), `total` is the number of requests so far, and `failed` is how many of them failed.

- `budget_left(slo, total, failed) -> float`: how many more requests may fail. The budget is `(1 - slo) × total`. The result is negative when you have overspent.
- `burn_rate(slo, total, failed) -> float`: how fast you are spending. It is the actual failure share divided by the allowed share, `(failed / total) / (1 - slo)`. `1.0` means you will use exactly the whole budget. With no traffic (`total` is 0), return `0.0`.

Do not round. The tests allow for tiny floating-point differences.

```python
budget_left(0.999, 1_000_000, 400)   # 600.0  (1,000 allowed, 400 used)
burn_rate(0.999, 1_000_000, 400)     # 0.4
```
