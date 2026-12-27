from solution import get_invoice

DB = {41: {"owner": "amina", "total": 12000}, 42: {"owner": "tunde", "total": 90000}}
AMINA = {"id": "amina", "role": "customer"}
SUPPORT = {"id": "lerato", "role": "support"}


def test_the_owner_can_read_their_invoice():
    got = get_invoice(AMINA, 41, DB)
    assert got == DB[41], f"amina owns 41, got {got!r}"


def test_another_customer_cannot_read_it():
    got = get_invoice(AMINA, 42, DB)
    assert got is None, f"42 belongs to tunde, so amina gets None, got {got!r}"


def test_support_can_read_any_invoice():
    got = get_invoice(SUPPORT, 42, DB)
    assert got == DB[42], f"support may read 42, got {got!r}"


def test_nobody_logged_in_gets_none():
    got = get_invoice(None, 41, DB)
    assert got is None, f"user is None, so return None, got {got!r}"


def test_missing_and_not_yours_look_the_same():
    for user in (AMINA, SUPPORT):
        try:
            got = get_invoice(user, 99, DB)
        except Exception as e:
            raise AssertionError(f"a missing invoice should return None, but it raised {type(e).__name__}")
        assert got is None, f"invoice 99 doesn't exist, want None, got {got!r}"
