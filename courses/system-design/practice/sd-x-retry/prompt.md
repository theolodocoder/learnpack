# Retry with backoff, jitter and a deadline

Write `call_with_retry(fn, *, attempts, base, cap, deadline, clock, sleep, rng)`. It calls `fn()` and returns its result, retrying temporary failures.

- `attempts`: the most times `fn` may be called, counting the first call.
- `base`, `cap`: seconds, used for the waits.
- `deadline`: a time on the same scale as `clock()`. Never sleep past it.
- `clock()` returns the current time, `sleep(seconds)` waits, and `rng` is a `random.Random`. The tests pass fakes, so use these and not `time` or `random` directly.

Rules:

1. Retry only when `fn` raises `TemporaryError` (defined in the starter). Any other exception goes straight to the caller.
2. Before retry number `n` (counting from 0), wait `rng.uniform(0, min(cap, base * 2**n))`. Call `rng.uniform` once per wait. This is full jitter.
3. If `clock() + wait` would be **later than** `deadline`, do not sleep. Raise the last `TemporaryError` instead.
4. When the attempts run out, raise the last `TemporaryError`. Do not sleep after the final attempt.

```python
call_with_retry(charge, attempts=3, base=0.1, cap=2, deadline=clock() + 5,
                clock=clock, sleep=sleep, rng=random.Random())
# waits are at most 0.1 s, then 0.2 s
```
