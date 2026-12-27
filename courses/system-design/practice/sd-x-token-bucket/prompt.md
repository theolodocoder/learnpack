# Rate limit with a token bucket

Write a limiter for one client:

- `TokenBucket(rate, capacity, clock)`: `rate` is tokens added per second, `capacity` is the most the bucket holds. It starts full. `clock()` returns seconds.
- `allow() -> tuple[bool, float]`: one request asks to pass.
  - If at least one whole token is there, take it and return `(True, 0.0)`.
  - Otherwise take nothing and return `(False, retry_after)`, where `retry_after` is how many seconds until one whole token is there.

Tokens arrive steadily, in fractions too, and the bucket never holds more than `capacity`. Do not round `retry_after`.

```python
bucket = TokenBucket(rate=2, capacity=3, clock=clock)
# three calls at once pass, the fourth is refused:
bucket.allow()   # (False, 0.5): at 2 tokens a second, the next one is half a second away
```
