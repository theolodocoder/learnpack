# Put a budget on retries

When a dependency is down, every request wants to retry at once. A shared budget puts a limit on the total. Write:

- `RetryBudget(capacity, refill_per_s, clock)`: starts full, with `capacity` retries available.
- `try_spend() -> bool`: if at least one whole retry is available, uses it and returns `True`. Otherwise returns `False` and uses nothing.

The budget refills steadily by `refill_per_s` every second, in fractions too, and never holds more than `capacity`. `clock()` returns the current time in seconds.

```python
budget = RetryBudget(capacity=2, refill_per_s=0.5, clock=clock)
budget.try_spend()   # True
budget.try_spend()   # True
budget.try_spend()   # False
# two seconds later one retry is back
budget.try_spend()   # True
```

You do not need a timer. Each time `try_spend` runs, work out how much came back since the last call.
