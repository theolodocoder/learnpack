from solution import incident_scope


def event(time, token_id="k7", ip="198.51.100.23", action="read", record="inv-1", status=200):
    return {"time": time, "token_id": token_id, "ip": ip, "action": action, "record": record, "status": status}


def check(events, key, want):
    got = incident_scope(events, "k7")
    assert got is not None, "the token appears in the events, so don't return None"
    assert got[key] == want, f"{key}: want {want}, got {got[key]}"


def test_finds_first_and_last_use_in_any_order():
    events = [event(30), event(10), event(20)]
    check(events, "first", 10)
    check(events, "last", 30)


def test_ignores_other_tokens():
    events = [event(1, token_id="k1", ip="192.0.2.7", record="inv-9"), event(5, record="inv-2"), event(9, token_id="k1")]
    want = {"first": 5, "last": 5, "ips": ["198.51.100.23"], "records_read": ["inv-2"]}
    got = incident_scope(events, "k7")
    assert got == want, f"want {want}, got {got}"


def test_only_successful_reads_count_as_read():
    events = [event(1, record="inv-3"), event(2, record="inv-4", status=403), event(3, record="inv-5", action="list")]
    check(events, "records_read", ["inv-3"])


def test_a_refused_request_still_counts_as_use():
    events = [event(5), event(1, ip="203.0.113.9", status=403)]
    check(events, "first", 1)
    check(events, "ips", ["198.51.100.23", "203.0.113.9"])


def test_lists_are_sorted_without_repeats():
    events = [event(1, record="inv-8"), event(2, record="inv-2"), event(3, record="inv-8")]
    check(events, "records_read", ["inv-2", "inv-8"])
    check(events, "ips", ["198.51.100.23"])


def test_an_unknown_token_gives_none():
    for events in ([], [event(1, token_id="k1")]):
        got = incident_scope(events, "k7")
        assert got is None, f"k7 never appears, so return None, got {got!r}"
