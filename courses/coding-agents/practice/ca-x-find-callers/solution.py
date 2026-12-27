import ast


def find_callers(files, name):
    """Return sorted (path, line) pairs for every line that calls `name`."""
    callers = set()
    for path, source in files.items():
        for node in ast.walk(ast.parse(source)):
            if not isinstance(node, ast.Call):
                continue
            called = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
            if called == name:
                callers.add((path, node.lineno))
    return sorted(callers)
