import ast


def is_assert(node):
    if isinstance(node, ast.Assert):
        return True
    return isinstance(node, ast.Call) and getattr(node.func, "attr", "").startswith("assert")


def collect(source):
    """Map each test's name to (is it skipped, how many asserts), in file order."""
    tests = [
        node
        for node in ast.walk(ast.parse(source))
        if isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
    ]
    return {
        test.name: (
            any("skip" in ast.unparse(decorator) for decorator in test.decorator_list),
            sum(is_assert(node) for node in ast.walk(test)),
        )
        for test in sorted(tests, key=lambda test: test.lineno)
    }


def weakened_tests(old_src, new_src):
    """Return (test_name, reason) for each old test that got weaker."""
    new = collect(new_src)
    weakened = []
    for name, (was_skipped, old_count) in collect(old_src).items():
        if name not in new:
            weakened.append((name, "removed"))
            continue
        is_skipped, new_count = new[name]
        if is_skipped and not was_skipped:
            weakened.append((name, "skipped"))
        elif new_count < old_count:
            weakened.append((name, "fewer asserts"))
    return weakened
