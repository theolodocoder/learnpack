# Audit a requirements file

Write a small version of what `pip-audit` does, against a list of known problems.

```python
def audit(requirements: list[str], advisories: dict[str, str]) -> list[tuple[str, str]]: ...
```

- `requirements` holds the lines of a `requirements.txt`.
- `advisories` maps a package name to the **first fixed version**. Every older version is vulnerable.

Return `(name, problem)` tuples in file order:

- `(name, "unpinned")` if the line isn't in the form `name==version`.
- `(name, "vulnerable")` if it's pinned to a version older than the first fixed one.
- Nothing if the version is the fixed one or newer, or the package has no advisory.

Details:

- Skip blank lines and lines that start with `#`. Remove a comment at the end of a line (` #` and everything after it) and surrounding spaces.
- Names match ignoring case, and `_` and `-` count as the same. This applies to `advisories` too. Return names in lower case with `-`.
- Every version is three whole numbers with dots. Compare them as numbers: `1.9.0` is older than `1.10.0`.
- An unpinned line is a bare name, or a name followed by one of `>=`, `<=`, `~=`, `>` or `<` and a version.

## Example

```python
lines = ["# web", "Flask_Login==1.9.0", "requests>=2.0.0", "rich==13.0.0  # colours"]
audit(lines, {"flask-login": "1.10.0"})  # [('flask-login', 'vulnerable'), ('requests', 'unpinned')]
```
