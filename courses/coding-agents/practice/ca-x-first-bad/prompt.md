# Find the commit that broke it

Something worked last month and is broken today. Write `first_bad(commits, is_bad)`, which returns the first broken commit.

- `commits` is a list of commit ids, oldest first. It's never empty.
- `is_bad(commit)` returns `True` when that commit is broken. Pretend each call is a slow test run.
- Once a commit is bad, every later one is bad too. The last commit is always bad.

**Limit:** for 1,000 commits, call `is_bad` at most 10 times. Check the middle of the range, throw away half, and repeat. `git bisect` works this way.

```python
commits = ["a1", "b2", "c3", "d4"]
first_bad(commits, lambda c: c in ("c3", "d4"))   # "c3"
```
