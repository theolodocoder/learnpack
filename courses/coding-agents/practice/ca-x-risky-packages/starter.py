import difflib
import re


def normalise(name):
    """Write a package name the way PyPI compares them."""
    return re.sub(r"[-_.]+", "-", name).lower()


def risky_packages(old, new, known):
    """Return (name, suggestion) for each new package that isn't approved."""
    risky = []
    # TODO: skip names already in `old` or `known`
    # TODO: suggest the closest approved name, or None
    return risky
