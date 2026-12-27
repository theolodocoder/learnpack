# Fix the invoice leak

Change the number in the address and you can read another trader's invoice. Fix it.

```python
def get_invoice(user: dict | None, invoice_id: int, db: dict[int, dict]) -> dict | None: ...
```

- `user` is a dict such as `{"id": "amina", "role": "customer"}`, or `None` if nobody is logged in.
- `db` maps an invoice id to a dict with at least `"owner"`, which holds a user id.

Rules:

- Return the invoice if the user owns it.
- Return it if the user's role is exactly `"support"`, whoever owns it.
- In every other case return `None`: not logged in, not the owner, no such invoice.

"Not yours" and "doesn't exist" must look the same, so nobody can find out which numbers are real.

## Example

```python
db = {41: {"owner": "amina", "total": 12000}, 42: {"owner": "tunde", "total": 90000}}
amina = {"id": "amina", "role": "customer"}
get_invoice(amina, 41, db)  # {'owner': 'amina', 'total': 12000}
get_invoice(amina, 42, db)  # None
get_invoice(amina, 99, db)  # None
```
