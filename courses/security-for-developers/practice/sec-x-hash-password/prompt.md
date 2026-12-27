# Hash and check passwords

Write the two functions every login needs.

```python
def hash_password(password: str, iterations: int = 600_000) -> str: ...
def verify_password(password: str, stored: str) -> bool: ...
```

`hash_password` returns one string with four parts joined by `$`:

```
pbkdf2_sha256$<iterations>$<salt as hex>$<hash as hex>
```

- The salt is 16 new random bytes from `secrets.token_bytes(16)`, so the same password gives a different string each time.
- The hash is `pbkdf2_sha256(password_bytes, salt, iterations)`. It's already imported for you from the course's helper file. Encode the password as UTF-8.
- The default for `iterations` is `600_000`.

`verify_password` reads the cost and salt from `stored`, hashes the password again and compares with `hmac.compare_digest`.

- It returns `True` for the right password and `False` for a wrong one.
- It returns `False`, and never raises, if `stored` is damaged: not four parts, a different algorithm name, iterations that aren't a whole number of 1 or more, or a salt or hash that isn't hex.

The helper is written in plain Python so it also runs in the browser. At 600,000 rounds it can take several seconds, so use a small number while you try things.

## Example

```python
stored = hash_password("correct horse battery staple", iterations=1000)
stored.split("$")[:2]                                     # ['pbkdf2_sha256', '1000']
verify_password("correct horse battery staple", stored)  # True
verify_password("wrong", stored)                         # False
verify_password("anything", "damaged")                   # False
```
