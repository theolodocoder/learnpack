# Check a signed token

A JWT (JSON Web Token) is three pieces of base64url text joined by dots: `header.payload.signature`. Write the check your server runs before it trusts one.

```python
def verify_token(token: str, key: bytes, now: float) -> dict | None: ...
```

Return the payload as a dict only if **all** of these hold. Otherwise return `None`. Never raise.

1. There are exactly three parts.
2. The header is a JSON object whose `"alg"` is exactly `"HS256"`.
3. The signature equals HMAC-SHA256 of the text `header.payload` (the first two parts exactly as received), made with `key`. Compare with `hmac.compare_digest`.
4. The payload is a JSON object with a number in `"exp"`, and `now` is **less than** `exp`.

Bad base64, bad JSON and empty text all return `None`. The starter includes `decode`, which turns base64url text into bytes, and `make_token`, so you can try things. Real projects use a maintained library such as PyJWT for this and pass it the one algorithm they accept.

## Example

```python
key = b"demo-key-for-practice-only"
token = make_token({"user": "amina", "exp": 1000}, key)
verify_token(token, key, now=999)          # {'user': 'amina', 'exp': 1000}
verify_token(token, key, now=1000)         # None
verify_token(token, b"other key", now=1)   # None
```
