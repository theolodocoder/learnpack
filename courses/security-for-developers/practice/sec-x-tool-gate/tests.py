from solution import gate

TOOLS = {
    "get_order": {"scope": "orders:read", "args": ["account", "order"], "needs_approval": False},
    "refund": {"scope": "orders:refund", "args": ["account", "order"], "needs_approval": True},
}
AMINA = {"id": "amina", "scopes": ["orders:read", "orders:refund"]}
READER = {"id": "kofi", "scopes": ["orders:read"]}


def check(want, tool, args, user=AMINA, approved=False):
    got = gate({"tool": tool, "args": args}, user, TOOLS, approved=approved)
    assert got == want, f"{tool} {args} for {user['id']}, approved={approved}: want {want!r}, got {got!r}"


def test_reading_your_own_order_runs():
    check("run", "get_order", {"order": 41, "account": "amina"})


def test_another_account_is_denied():
    check("deny", "get_order", {"account": "tunde", "order": 42})


def test_a_refund_asks_first():
    check("ask", "refund", {"account": "amina", "order": 41})
    check("run", "refund", {"account": "amina", "order": 41}, approved=True)


def test_unknown_tools_and_wrong_arguments_are_denied():
    check("deny", "delete_user", {"account": "amina"})
    check("deny", "get_order", {"account": "amina", "order": 41, "as_admin": True})
    check("deny", "get_order", {"order": 41})


def test_a_missing_scope_is_denied():
    check("deny", "refund", {"account": "kofi", "order": 7}, user=READER)


def test_approval_never_overrides_a_deny():
    check("deny", "refund", {"account": "tunde", "order": 42}, approved=True)
    check("deny", "refund", {"account": "kofi", "order": 7}, user=READER, approved=True)
    check("deny", "delete_user", {"account": "amina"}, approved=True)
