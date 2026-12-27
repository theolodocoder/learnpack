# Question every new package

Write `risky_packages(old, new, known)`. It returns the newly added packages that your team hasn't approved.

- `old` and `new` are lists of package names before and after the change.
- `known` is your team's list of approved packages.

Return a list of `(name, suggestion)` pairs, in the order of `new`.

**Rules:**

- **Compare names the way PyPI does.** Capitals don't matter, and `-`, `_` and `.` are the same. So `Flask` equals `flask`, and `typing_extensions` equals `typing-extensions`.
- Skip packages that were already in `old`, and packages in `known`.
- `name` is written as it appears in `new`.
- `suggestion` is the closest approved name, written as in `known`, or `None` if nothing is close. Use `difflib.get_close_matches` with `n=1` and `cutoff=0.8` on the normalised names.

```python
risky_packages(["flask"], ["Flask", "reqeusts", "tablemagic"], ["flask", "requests"])
# [("reqeusts", "requests"), ("tablemagic", None)]
```

A name in this list isn't proof of a problem. It means that someone has to look it up before installing.
