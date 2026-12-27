import hmac
import secrets

from kdf import pbkdf2_sha256

ALGORITHM = "pbkdf2_sha256"


def hash_password(password: str, iterations: int = 600_000) -> str:
    """Return "pbkdf2_sha256$<iterations>$<salt hex>$<hash hex>" with a new random salt."""
    salt = secrets.token_bytes(16)
    digest = pbkdf2_sha256(password.encode(), salt, iterations)
    return f"{ALGORITHM}${iterations}${salt.hex()}${digest.hex()}"


def verify_password(password: str, stored: str) -> bool:
    """Return True only if the password matches. A damaged record returns False."""
    try:
        algorithm, iterations, salt, expected = stored.split("$")
        if algorithm != ALGORITHM:
            return False
        # A cost below 1 makes the helper raise ValueError, which is caught here too.
        digest = pbkdf2_sha256(password.encode(), bytes.fromhex(salt), int(iterations))
        return hmac.compare_digest(digest, bytes.fromhex(expected))
    except ValueError:
        return False
