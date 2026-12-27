# When in doubt, say no

The permission check lives in another service, and services break. Wrap it so that a broken check never lets anyone in.

```python
def is_allowed(check, user: str) -> bool: ...
```

- Call `check(user)` once.
- Return `True` only if the result is exactly the value `True`.
- Return `False` for everything else: `False`, `None`, `1`, a string such as `"error"`, or any `Exception` raised by the check.
- Always return a real `True` or `False`.

## Example

```python
def broken(user):
    raise TimeoutError("permission service did not answer")

is_allowed(lambda user: user == "amina", "amina")  # True
is_allowed(lambda user: "error", "amina")          # False
is_allowed(broken, "amina")                        # False
```
