import base64
import hashlib
import hmac
import json

from solution import verify_token

KEY = b"test-key-only-for-this-exercise"


def b64(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def make(payload, key=KEY, alg="HS256", sign=True):
    body = b64(json.dumps({"alg": alg}).encode()) + "." + b64(json.dumps(payload).encode())
    return body + "." + (b64(hmac.new(key, body.encode(), hashlib.sha256).digest()) if sign else "")


def rejected(token, why, now=100):
    try:
        got = verify_token(token, KEY, now)
    except Exception as e:
        raise AssertionError(f"{why}: return None, but it raised {type(e).__name__}")
    assert got is None, f"{why}: want None, got {got!r}"


def test_a_genuine_token_returns_its_payload():
    payload = {"user": "amina", "exp": 200}
    got = verify_token(make(payload), KEY, 100)
    assert got == payload, f"want {payload}, got {got!r}"


def test_a_changed_payload_is_rejected():
    header, _, signature = make({"user": "amina", "exp": 200}).split(".")
    forged = b64(json.dumps({"user": "admin", "exp": 200}).encode())
    rejected(f"{header}.{forged}.{signature}", "the payload was changed after signing")


def test_a_token_signed_with_another_key_is_rejected():
    rejected(make({"user": "amina", "exp": 200}, key=b"attacker"), "signed with the wrong key")


def test_only_the_hs256_algorithm_is_accepted():
    rejected(make({"user": "admin", "exp": 200}, alg="none", sign=False), "alg is none and there is no signature")
    rejected(make({"user": "admin", "exp": 200}, alg="none"), "the header's alg must be exactly HS256")


def test_expired_tokens_are_rejected():
    rejected(make({"user": "amina", "exp": 200}), "now equals exp, so it has expired", now=200)
    rejected(make({"user": "amina"}), "a token with no exp")


def test_malformed_tokens_are_rejected():
    good = make({"user": "amina", "exp": 200})
    for token in ("", "abc", "a.b.c", good + ".extra", good.rsplit(".", 1)[0], make(["not", "a", "dict"])):
        rejected(token, f"malformed token {token[:20]!r}")
