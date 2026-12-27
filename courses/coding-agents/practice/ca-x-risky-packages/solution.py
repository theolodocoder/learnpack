import difflib
import re


def normalise(name):
    """Write a package name the way PyPI compares them."""
    return re.sub(r"[-_.]+", "-", name).lower()


def risky_packages(old, new, known):
    """Return (name, suggestion) for each new package that isn't approved."""
    already = {normalise(name) for name in old}
    approved = {normalise(name): name for name in known}
    risky = []
    for name in new:
        key = normalise(name)
        if key in already or key in approved:
            continue
        close = difflib.get_close_matches(key, list(approved), n=1, cutoff=0.8)
        risky.append((name, approved[close[0]] if close else None))
    return risky
