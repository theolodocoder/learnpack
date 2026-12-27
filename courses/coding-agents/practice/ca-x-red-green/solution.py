def is_test(path):
    return path.split("/")[-1].startswith("test_")


def followed_red_green(events):
    """Return True when the log shows one honest red-to-green cycle."""
    code_edits = [i for i, (kind, what) in enumerate(events) if kind == "edit" and not is_test(what)]
    if not code_edits:
        return False
    before, after = events[: code_edits[0]], events[code_edits[0] :]
    if ("run", "fail") not in before:
        return False
    if any(kind == "edit" and is_test(what) for kind, what in after):
        return False
    return events[-1] == ("run", "pass")
