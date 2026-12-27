def outcome(fn, args):
    try:
        return ("returned", fn(*args))
    except Exception as error:
        return ("raised", type(error))


def behaviour_diff(old, new, inputs):
    """Return the argument tuples where old and new behave differently."""
    return [args for args in inputs if outcome(old, args) != outcome(new, args)]
