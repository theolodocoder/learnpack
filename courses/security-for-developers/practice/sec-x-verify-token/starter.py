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
    # TODO: this trusts anything. Check the parts, the algorithm, the signature, then the expiry.
    try:
        return json.loads(decode(token.split(".")[1]))
    except (ValueError, IndexError):
        return None


if __name__ == "__main__":
    token = make_token({"user": "amina", "exp": 1000}, b"demo-key")
    print(verify_token(token, b"other-key", now=1))  # want None
