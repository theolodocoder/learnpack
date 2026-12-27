def can(user: str | None, action: str, resource: dict) -> bool:
    """Return True only if the table allows this user to do this action."""
    # TODO: work out the user's role, then look the action up in a table
    # TODO: deny everything the table doesn't mention
    return user is not None


if __name__ == "__main__":
    invoice = {"owner": "amina", "members": {"tunde": "viewer"}}
    print(can("tunde", "edit", invoice))  # want False
