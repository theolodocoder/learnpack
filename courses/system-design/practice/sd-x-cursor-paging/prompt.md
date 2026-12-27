# Page through events without gaps

Write `list_events(db, limit, cursor=None) -> tuple[list, str | None]`. It returns one page of events, newest first, and a cursor for the next page.

`db` is an open `sqlite3` connection with this table:

```sql
CREATE TABLE events (id INTEGER PRIMARY KEY, title TEXT NOT NULL, created_at INTEGER NOT NULL)
```

Rules:

- Each row in the list is a tuple `(id, title, created_at)`.
- Order: newest `created_at` first. When two events have the same `created_at`, the **higher `id`** comes first.
- `cursor=None` means the first page. Otherwise it is a string your function returned earlier, and the page continues right after the last row the caller saw.
- Never return more than `MAX_PAGE = 50` rows, even if `limit` is larger. (`limit` is always at least 1 in the tests.)
- The second value is `None` when no rows are left, **even if the last page is exactly full**. Fetching one extra row tells you.
- A string that is not a valid cursor, including the empty string `""`, raises `ValueError`.

You choose what the cursor looks like inside. It must be a `str`.

```python
page, cursor = list_events(db, 2)          # [(5, "Jazz night", 900), (4, "Comedy", 800)], "..."
page, cursor = list_events(db, 2, cursor)  # the next two
```
