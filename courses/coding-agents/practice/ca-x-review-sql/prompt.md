# Review and fix: customer search

An agent wrote `find_user(conn, name)`. Its one test looks up "Thandi" and passes. The function builds its SQL by pasting the name into the text, so a name can change what the query means.

Fix it. Keep the signature and the return value:

- `conn` is a `sqlite3` connection. The table is `customers(id, name)`.
- Return the matching `(id, name)` row, or `None` when nobody has exactly that name.
- `x' or '1'='1` is just an odd name that nobody has, so it returns `None`.
- `o'neil` is a real customer and must be found.

```python
find_user(conn, "Thandi")   # (1, "Thandi")
```

With `sqlite3`, write `?` where the value goes and pass the values separately as a tuple.
