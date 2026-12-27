# Spot records that need a stronger hash

Computers get faster, so you raise the cost over time. You can only rehash when the user logs in, because that's the one moment you have the password. Write the check that runs after a good login.

```python
def needs_rehash(stored: str, min_iterations: int) -> bool: ...
```

Records look like `pbkdf2_sha256$<iterations>$<salt>$<hash>`.

- Return `True` if the record's iterations are **lower** than `min_iterations`.
- Return `False` if they are equal or higher.
- Return `True` if the algorithm isn't `pbkdf2_sha256`.
- Return `True` if the record can't be read: not four parts, or iterations that aren't a whole number.

## Example

```python
needs_rehash("pbkdf2_sha256$1000$ab$cd", 600_000)    # True
needs_rehash("pbkdf2_sha256$600000$ab$cd", 600_000)  # False
needs_rehash("md5$600000$ab$cd", 600_000)            # True
```
