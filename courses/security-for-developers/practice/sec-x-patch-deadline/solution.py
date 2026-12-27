def patch_deadline(exposed: bool, in_kev: bool, automatable: bool, total_control: bool) -> int | None:
    """Return days to fix (3, 14 or 60), or None for the next upgrade."""
    yes = sum([in_kev, automatable, total_control])
    if yes == 3:
        return 3
    if exposed:
        return {2: 3, 1: 14, 0: 60}[yes]
    if in_kev:
        return 14
    return 60 if automatable else None
