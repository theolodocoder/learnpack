def first_block(steps: list[str], controls: list[str], stops: dict[str, list[str]]) -> int | None:
    """Return the index of the first step stopped by a switched-on control, or None."""
    for index, step in enumerate(steps):
        if any(step in stops.get(control, []) for control in controls):
            return index
    return None
