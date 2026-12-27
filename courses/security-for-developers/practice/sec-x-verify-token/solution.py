import base64
import hashlib
import hmac
import json


def decode(text: str) -> bytes:
    """Turn base64url text (without padding) into bytes. Raises ValueError on bad input."""
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def make_token(payload: dict, key: bytes) -> str:
    """Make a signed token to try your function on."""
    body = encode(b'{"alg":"HS256","typ":"JWT"}') + "." + encode(json.dumps(payload).encode())
    return body + "." + encode(hmac.new(key, body.encode(), hashlib.sha256).digest())


def verify_token(token: str, key: bytes, now: float) -> dict | None:
    """Return the payload if the token is genuine and not expired, else None."""
    try:
        header, payload, signature = token.split(".")
        if json.loads(decode(header))["alg"] != "HS256":
            return None
        expected = hmac.new(key, f"{header}.{payload}".encode(), hashlib.sha256).digest()
        if not hmac.compare_digest(decode(signature), expected):
            return None
        claims = json.loads(decode(payload))
        return claims if now < claims["exp"] else None
    except (ValueError, KeyError, TypeError):  # not three parts, bad base64 or JSON, wrong shape
        return None
