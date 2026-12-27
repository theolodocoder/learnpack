# Percentiles and errors from log lines

Each request to Seatly writes one line of JSON:

```json
{"path": "/bookings", "ms": 50, "status": 201}
```

Write `summarize(log_lines) -> dict`, which turns a list of such lines (strings) into:

- `p50`, `p95`, `p99`: percentiles of `ms`, using **nearest rank**: sort the values, take position `ceil(p / 100 × count)`, counting from 1. The result is always one of the real values.
- `error_rate`: the share of good lines whose `status` is 500 or more, from 0 to 1. A 4xx is the client's mistake and does not count.
- `bad_lines`: how many lines could not be used.

A line is bad if it is not valid JSON, is not a JSON object, or lacks `ms` or `status`. Count it and leave it out of everything else. When both fields are there, they are always numbers.

With no good lines, the three percentiles are `None` and `error_rate` is `0.0`.

```python
summarize(['{"ms": 50, "status": 201}', '{"ms": 90, "status": 503}', 'oops'])
# {"p50": 50, "p95": 90, "p99": 90, "error_rate": 0.5, "bad_lines": 1}
```

> **Note:** `0.07 * 100` is `7.000000000000001` in floating point, and `ceil` turns that into 8. Multiply the whole numbers first (`p * count / 100`) to stay exact.
