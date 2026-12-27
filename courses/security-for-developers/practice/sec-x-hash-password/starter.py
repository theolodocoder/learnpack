import hmac
import secrets

from kdf import pbkdf2_sha256  # pbkdf2_sha256(password: bytes, salt: bytes, iterations: int) -> bytes


def hash_password(password: str, iterations: int = 600_000) -> str:
    """Return "pbkdf2_sha256$<iterations>$<salt hex>$<hash hex>" with a new random salt."""
    # TODO: make a salt, hash the password, join the four parts with "$"
    return password


def verify_password(password: str, stored: str) -> bool:
    """Return True only if the password matches. A damaged record returns False."""
    # TODO: split stored, check each part, hash again, compare with hmac.compare_digest
    return password == stored


if __name__ == "__main__":
    print(hash_password("correct horse battery staple", iterations=1000))
