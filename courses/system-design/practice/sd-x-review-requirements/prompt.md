# Find the targets nobody can test

Seatly's product owner sent a list of quality targets. Write `review_requirements(reqs: list[dict]) -> list[str]`, which returns the `id` of every target that **cannot** be tested.

Each item has an `id` and should have three more fields:

- `metric`: what is measured, as text, such as `"search p95 latency"`
- `target`: the number to reach, such as `500`
- `unit`: what the number means, as text, such as `"ms"`

Rules:

- A target cannot be tested if any of the three fields is **missing**, is `None`, or (for text) is empty or only spaces.
- `target` must be a number (`int` or `float`). Text such as `"fast"` makes the item untestable.
- A `target` of `0` is a real number, so it is fine ("0 seats sold twice").
- Return the ids in the same order as the input. An empty list gives `[]`.

```python
reqs = [
    {"id": "search", "metric": "p95 latency", "target": 500, "unit": "ms"},
    {"id": "speed", "metric": "page load", "target": "fast", "unit": "ms"},
    {"id": "oversell", "metric": "seats sold twice", "target": 0, "unit": "seats"},
    {"id": "uptime", "metric": "successful bookings", "target": 99.9},
]
review_requirements(reqs)   # ["speed", "uptime"]
```
