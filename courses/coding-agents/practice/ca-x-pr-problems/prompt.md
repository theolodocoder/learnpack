# Check a pull request before you send it

Write `pr_problems(pr, max_lines)`. It returns a list of problems as text.

```python
pr = {
    "lines_changed": 120,
    "kinds": ["behaviour", "tests"],   # any of "behaviour", "refactor", "tests", "docs"
    "evidence": "pytest: 14 passed",
}
```

**The problems, with the exact text, in the order to return them:**

1. `"too big"`: `lines_changed` is more than `max_lines`. Exactly `max_lines` is fine.
2. `"mixed refactor and behaviour"`: `kinds` contains both.
3. `"no tests"`: `kinds` contains `"behaviour"` but not `"tests"`.
4. `"no evidence"`: `evidence` is empty or only spaces. This applies to every PR, docs included.

A clean PR returns `[]`. A docs-only PR needs no tests.

```python
pr_problems({"lines_changed": 900, "kinds": ["behaviour"], "evidence": ""}, 300)
# ["too big", "no tests", "no evidence"]
```

There's no agreed industry number for `max_lines`, so the caller chooses it.
