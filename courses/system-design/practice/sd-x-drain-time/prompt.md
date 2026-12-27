# How long until the queue catches up?

After an outage, a queue holds a **backlog**: jobs waiting to be done. New jobs keep arriving while the workers catch up. Write `drain_time(backlog, arrival_per_s, capacity_per_s) -> float | None`.

- Return the number of seconds until the backlog is empty. Only the spare capacity, `capacity_per_s - arrival_per_s`, reduces the backlog.
- A backlog of `0` is already empty: return `0.0`, whatever the rates.
- Otherwise, if capacity is **not greater than** arrivals, the queue never catches up: return `None`.
- Do not round.

```python
drain_time(600, 10, 40)     # 20.0
drain_time(600, 40, 40)     # None
```
