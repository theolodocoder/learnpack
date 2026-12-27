# Fix an injectable query

This search builds SQL by pasting the name into the text. Fix it.

```python
def find_user(conn: sqlite3.Connection, name: str) -> list[tuple]: ...
```

- The table is `users(id, name, email)`.
- Return the `(id, name)` rows whose name is exactly `name`, ordered by `id`.
- Every name is allowed, including ones with quotes. Don't change or reject the input.
- The value of `name` must never appear inside the SQL text. Send it separately with a `?` placeholder. The tests look at the SQL you run.

## Example

```python
find_user(conn, "Amina")        # [(1, 'Amina')]
find_user(conn, "O'Brien")      # [(3, "O'Brien")]
find_user(conn, "' OR 1=1 --")  # []
```
