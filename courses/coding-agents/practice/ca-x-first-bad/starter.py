def first_bad(commits, is_bad):
    """Return the first commit for which is_bad(commit) is True."""
    # TODO: this checks every commit in turn. Halve the range instead.
    for commit in commits:
        if is_bad(commit):
            return commit
