import ast


def weakened_tests(old_src, new_src):
    """Return (test_name, reason) for each old test that got weaker."""
    weakened = []
    # TODO: collect the tests in each version
    # TODO: compare them: removed, then skipped, then fewer asserts
    return weakened
