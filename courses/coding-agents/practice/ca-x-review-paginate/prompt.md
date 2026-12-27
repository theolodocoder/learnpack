# Review and fix: pagination

An agent wrote `paginate(items, page, size)` for the bookings list. It runs without errors and looks tidy. Trace it with real values, find what's wrong, and fix it.

**What it should do:**

- Return the items for one page as a list. Pages are numbered from **1**.
- The last page may be shorter than `size`.
- A page past the end returns `[]`.
- A `page` below 1 raises `ValueError`.
- `size` is always 1 or more, so you don't need to check it.

```python
paginate(["a", "b", "c"], 1, 2)   # ["a", "b"]
paginate(["a", "b", "c"], 2, 2)   # ["c"]
```
