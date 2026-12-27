# Slow down password guessing

Write a throttle that stops login attempts on an account after too many failures.

```python
class Throttle:
    def __init__(self, limit: int, window: int): ...
    def allowed(self, account: str, now: float) -> bool: ...
    def fail(self, account: str, now: float) -> None: ...
    def success(self, account: str) -> None: ...
```

- `fail` records one failed login at time `now` (seconds).
- `allowed` returns `False` when the account has `limit` or more failures that are **less than** `window` seconds old. Otherwise `True`.
- A failure that is exactly `window` seconds old no longer counts.
- `success` clears the account's failures.
- Each account is counted separately. An account with no failures is allowed.

Time is passed in as `now`. Don't call `time.time()`, so tests can pretend it's any moment.

## Example

```python
throttle = Throttle(limit=3, window=60)
for second in (0, 1, 2):
    throttle.fail("amina", second)
throttle.allowed("amina", 3)   # False
throttle.allowed("tunde", 3)   # True
throttle.allowed("amina", 60)  # True
```
