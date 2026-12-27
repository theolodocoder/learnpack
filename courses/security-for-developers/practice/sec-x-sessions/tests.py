from solution import Sessions


def fresh():
    return Sessions(idle=600, absolute=3600)


def test_tokens_are_long_random_and_map_to_the_user():
    s = fresh()
    a, b = s.create("amina", 0), s.create("amina", 0)
    assert a != b and len(a) >= 43, "each token should be a new secrets.token_urlsafe(32)"
    assert s.get(a, 1) == "amina", "a live token should return its user"
    assert s.get("made-up", 1) is None, "an unknown token should return None"


def test_idle_limit_ends_a_quiet_session():
    s = fresh()
    token = s.create("amina", 0)
    assert s.get(token, 599) == "amina", "599 seconds is inside the idle limit of 600"
    assert s.get(token, 1198) == "amina", "the last get counted as activity, so 599 more seconds is fine"
    assert s.get(token, 1798) is None, "600 quiet seconds should end the session"


def test_absolute_limit_ends_even_a_busy_session():
    s = fresh()
    token = s.create("amina", 0)
    for now in range(500, 3600, 500):
        assert s.get(token, now) == "amina", f"the session is busy and should live at {now}"
    assert s.get(token, 3600) is None, "3600 seconds after creation the session must end"


def test_rotation_replaces_the_token():
    s = fresh()
    old = s.create("amina", 0)
    new = s.rotate(old, 10)
    assert new and new != old, "rotate should return a different token"
    assert s.get(old, 11) is None, "the old token must stop working"
    assert s.get(new, 11) == "amina", "the new token should keep the user"
    assert s.rotate("made-up", 11) is None, "rotating an unknown token should return None"


def test_rotation_does_not_extend_the_absolute_limit():
    s = fresh()
    token = s.create("amina", 0)
    for now in range(500, 3600, 500):
        token = s.rotate(token, now)
    assert s.get(token, 3600) is None, "keep the original creation time when you rotate"


def test_logout_ends_the_session_on_the_server():
    s = fresh()
    token = s.create("amina", 0)
    s.logout(token)
    s.logout("made-up")  # must not raise
    assert s.get(token, 1) is None, "a copied token must be useless after logout"
