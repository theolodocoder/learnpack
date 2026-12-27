from solution import Router


def test_a_user_who_has_not_written_reads_from_a_replica():
    got = Router({"r1": 40, "r2": 42}).choose("ada")
    assert got == "r2", f"Any replica will do, and r2 has the highest position. Got {got!r}"
    got = Router({"r2": 42, "r1": 42}).choose("ada")
    assert got == "r1", f"Both are at 42, so the first name alphabetically is r1. Got {got!r}"


def test_a_recent_writer_reads_from_the_primary():
    router = Router({"r1": 40, "r2": 42})
    router.record_write("ada", 43)
    got = router.choose("ada")
    assert got == "primary", f"No replica has write 43 yet, so ada must read from the primary. Got {got!r}"


def test_reads_return_to_a_replica_once_it_catches_up():
    positions = {"r1": 40, "r2": 42}
    router = Router(positions)
    router.record_write("ada", 43)
    positions["r1"] = 43
    got = router.choose("ada")
    assert got == "r1", f"r1 has reached write 43 exactly, so it is safe. Got {got!r}"


def test_needs_fresh_always_uses_the_primary():
    got = Router({"r1": 40}).choose("ada", needs_fresh=True)
    assert got == "primary", f"needs_fresh means primary, got {got!r}"


def test_other_users_are_not_affected():
    router = Router({"r1": 40})
    router.record_write("ada", 43)
    got = router.choose("tunde")
    assert got == "r1", f"tunde wrote nothing, so a replica is fine. Got {got!r}"


def test_an_older_position_reported_late_does_not_replace_a_newer_one():
    router = Router({"r1": 42})
    router.record_write("ada", 43)
    router.record_write("ada", 41)
    got = router.choose("ada")
    assert got == "primary", f"ada's highest write is still 43, and r1 is at 42. Got {got!r}"
