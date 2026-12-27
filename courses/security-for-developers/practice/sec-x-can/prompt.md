# One function that decides

Invoices can be shared. Put the whole permission rule in one function so every route can call it.

```python
def can(user: str | None, action: str, resource: dict) -> bool: ...
```

A resource looks like this:

```python
invoice = {"owner": "amina", "members": {"tunde": "viewer", "kofi": "editor"}}
```

| Role | Allowed actions |
|---|---|
| owner | `read`, `edit`, `delete` |
| editor | `read`, `edit` |
| viewer | `read` |

Rules:

- The user in `"owner"` has the owner role. Anyone else has the role listed for them in `"members"`.
- Everything not in the table is denied: a user who isn't listed, a role that isn't in the table, an action that isn't in the table.
- `None` means nobody is logged in and is always denied, even if `"owner"` is also `None`.
- Return `True` or `False`. Never raise.

## Example

```python
can("amina", "delete", invoice)  # True
can("tunde", "read", invoice)    # True
can("tunde", "edit", invoice)    # False
can("wanjiru", "read", invoice)  # False
can("amina", "export", invoice)  # False
```
