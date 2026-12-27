ALLOWED = {
    "owner": {"read", "edit", "delete"},
    "editor": {"read", "edit"},
    "viewer": {"read"},
}


def can(user: str | None, action: str, resource: dict) -> bool:
    """Return True only if the table allows this user to do this action."""
    if user is None:
        return False
    role = "owner" if user == resource["owner"] else resource["members"].get(user)
    return action in ALLOWED.get(role, set())
