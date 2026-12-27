import inspect

from kdf import pbkdf2_sha256
from solution import hash_password, verify_password

PASSWORD = "market day in Kano"


def test_the_record_holds_algorithm_cost_salt_and_hash():
    parts = hash_password(PASSWORD, iterations=1000).split("$")
    assert len(parts) == 4, f"want four parts joined by $, got {len(parts)}"
    assert parts[:2] == ["pbkdf2_sha256", "1000"], f"start with the algorithm and the cost, got {parts[:2]}"
    salt = bytes.fromhex(parts[2])
    assert len(salt) == 16, f"the salt should be 16 bytes, got {len(salt)}"
    want = pbkdf2_sha256(PASSWORD.encode(), salt, 1000).hex()
    assert parts[3] == want, "the last part should be pbkdf2_sha256(password, salt, iterations) as hex"


def test_same_password_gives_two_different_records():
    first, second = hash_password(PASSWORD, 1000), hash_password(PASSWORD, 1000)
    assert first.split("$")[2] != second.split("$")[2], "make a new random salt every time"


def test_right_password_passes_and_wrong_one_fails():
    stored = hash_password(PASSWORD, iterations=1000)
    assert verify_password(PASSWORD, stored) is True, "the right password should return True"
    assert verify_password(PASSWORD + " ", stored) is False, "a different password should return False"


def test_reads_the_cost_from_the_record():
    stored = hash_password(PASSWORD, iterations=250)
    assert verify_password(PASSWORD, stored) is True, "use the iterations saved in the record, not a fixed number"


def test_damaged_records_return_false():
    good = hash_password(PASSWORD, iterations=1000)
    _, cost, salt, digest = good.split("$")
    damaged = {
        "empty": "",
        "three parts": f"pbkdf2_sha256${cost}${salt}",
        "other algorithm": f"md5${cost}${salt}${digest}",
        "cost is a word": f"pbkdf2_sha256$many${salt}${digest}",
        "cost is zero": f"pbkdf2_sha256$0${salt}${digest}",
        "salt is not hex": f"pbkdf2_sha256${cost}$zz${digest}",
        "hash is not hex": f"pbkdf2_sha256${cost}${salt}$zz",
    }
    for why, stored in damaged.items():
        try:
            got = verify_password(PASSWORD, stored)
        except Exception as e:
            raise AssertionError(f"a damaged record ({why}) should return False, but it raised {type(e).__name__}")
        assert got is False, f"a damaged record ({why}) should return False, got {got!r}"


def test_default_cost_is_600000():
    got = inspect.signature(hash_password).parameters["iterations"].default
    assert got == 600_000, f"the default for iterations should be 600_000, got {got!r}"
