# Sort safely

A page lets the visitor pick the sort order: `?sort=price`. A placeholder can't stand in for a column name, so you need another way.

```python
def list_products(conn: sqlite3.Connection, sort: str) -> list[tuple]: ...
```

- The table is `products(name, price)`.
- `sort` may be exactly `"name"` or `"price"`. Return all `(name, price)` rows from lowest to highest by that column.
- If two products have the same price, order them by name.
- Any other value, including `"NAME"`, `""` and anything longer, raises `ValueError` before any SQL runs.

## Example

```python
list_products(conn, "price")   # [('Beans', 900), ('Rice', 1500)]
list_products(conn, "rating")  # raises ValueError
```
