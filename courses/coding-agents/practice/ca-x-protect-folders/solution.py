import posixpath


def pre_tool_use(event, protected):
    """Return (exit_code, message). Exit code 2 blocks the action."""
    if event["tool"] == "read":
        return 0, ""
    path = posixpath.normpath(event["path"])
    for folder in protected:
        if path == folder or path.startswith(folder + "/"):
            return 2, f"Blocked: {event['path']} is protected. Ask a person to change it."
    return 0, ""
