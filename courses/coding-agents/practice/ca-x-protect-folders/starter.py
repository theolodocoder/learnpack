import posixpath


def pre_tool_use(event, protected):
    """Return (exit_code, message). Exit code 2 blocks the action."""
    # TODO: let reads through
    # TODO: tidy the path, then compare it with each protected folder
    return 0, ""
