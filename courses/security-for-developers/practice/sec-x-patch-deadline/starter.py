def patch_deadline(exposed: bool, in_kev: bool, automatable: bool, total_control: bool) -> int | None:
    """Return days to fix (3, 14 or 60), or None for the next upgrade."""
    # TODO: follow the table in the task
    return 60


if __name__ == "__main__":
    print(patch_deadline(True, True, True, True))  # want 3
