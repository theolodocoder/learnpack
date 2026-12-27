"""PBKDF2-HMAC-SHA256 in plain Python, for exercises that must also run in the browser.

It gives the same bytes as hashlib.pbkdf2_hmac("sha256", ...), only slower.
In a real project use Argon2id from a maintained library, not this file.
"""
import hashlib
import hmac


def pbkdf2_sha256(password: bytes, salt: bytes, iterations: int, length: int = 32) -> bytes:
    """Derive `length` bytes from a password. More iterations make every guess slower."""
    if iterations < 1 or length < 1:
        raise ValueError("iterations and length must be at least 1")
    keyed = hmac.new(password, digestmod=hashlib.sha256)

    def mac(message: bytes) -> bytes:
        h = keyed.copy()
        h.update(message)
        return h.digest()

    out = b""
    block = 1
    while len(out) < length:
        u = mac(salt + block.to_bytes(4, "big"))
        total = int.from_bytes(u, "big")
        for _ in range(iterations - 1):
            u = mac(u)
            total ^= int.from_bytes(u, "big")
        out += total.to_bytes(32, "big")
        block += 1
    return out[:length]
