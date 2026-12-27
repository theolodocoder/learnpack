from solution import can

INVOICE = {"owner": "amina", "members": {"tunde": "viewer", "kofi": "editor", "maria": "boss"}}


def check(user, action, want, resource=INVOICE):
    try:
        got = can(user, action, resource)
    except Exception as e:
        raise AssertionError(f"can({user!r}, {action!r}) should return {want}, but it raised {type(e).__name__}")
    assert got is want, f"can({user!r}, {action!r}): want {want}, got {got!r}"


def test_the_owner_can_read_edit_and_delete():
    for action in ("read", "edit", "delete"):
        check("amina", action, True)


def test_an_editor_can_edit_but_not_delete():
    check("kofi", "edit", True)
    check("kofi", "delete", False)


def test_a_viewer_can_only_read():
    check("tunde", "read", True)
    check("tunde", "edit", False)


def test_strangers_and_unknown_roles_are_denied():
    check("wanjiru", "read", False)
    check("maria", "read", False)


def test_unknown_actions_are_denied_even_for_the_owner():
    check("amina", "export", False)


def test_nobody_logged_in_is_always_denied():
    check(None, "read", False)
    check(None, "read", False, resource={"owner": None, "members": {}})
