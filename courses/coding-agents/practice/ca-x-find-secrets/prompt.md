# Find secrets in a diff

Write `find_secrets(diff)`. It returns a list of `(file, line)` pairs, one for each **added** line that looks like it holds a secret.

> **Note:** this is a teaching model, not a security boundary. It knows three patterns, and most secrets match none of them. Real projects use a maintained scanner and their host's push protection.

**The three patterns:**

- **AWS-style:** the letters `AKIA` followed by 16 capital letters or digits.
- **GitHub-style:** `ghp_` followed by 36 letters or digits.
- **Private key:** `-----BEGIN `, then any capital letters and spaces, then `PRIVATE KEY-----`.

**Reading the diff:**

- `+++ b/config.py` names the new file. Return the path without `b/`.
- `@@ -10,2 +12,3 @@` starts a block. The number after the `+` is the new file's line number for the next line.
- A line starting with `+` is added and one starting with a space is unchanged. Both move the new line number on by 1.
- A line starting with `-` was removed. It isn't in the new file, so it doesn't move the number and is never reported.
- Ignore everything else, such as `diff --git` and `--- a/config.py`.

Return pairs in diff order, at most one per line. Never return or print the secret itself: a report full of secrets is another leak.

```python
# The diff adds an AWS-style key on line 2 of config.py
find_secrets(diff)   # [("config.py", 2)]
```

The tests build fake keys by joining strings, so scanners don't flag this course.
