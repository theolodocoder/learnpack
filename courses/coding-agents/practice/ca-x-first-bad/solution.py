def first_bad(commits, is_bad):
    """Return the first commit for which is_bad(commit) is True."""
    low, high = 0, len(commits) - 1  # the answer is always between these two
    while low < high:
        middle = (low + high) // 2
        if is_bad(commits[middle]):
            high = middle
        else:
            low = middle + 1
    return commits[low]
