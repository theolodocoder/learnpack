# Allow, ask or deny a command

Write `decide(command, rules)`. It returns `"allow"`, `"ask"` or `"deny"` for one shell command.

> **Note:** this is a teaching model, not a security boundary. Shells offer many ways to write the same action, and a text check can't know them all. Use your tool's real deny rules plus a sandbox.

`rules` holds three lists of command beginnings:

```python
rules = {
    "allow": ["git status", "pytest"],
    "ask": ["git push"],
    "deny": ["rm"],
}
decide("git status", rules)                # "allow"
decide("git status && rm -rf /", rules)    # "deny"
decide("npm install", rules)               # "ask", no rule covers it
```

**Rules, in this order:**

1. **Can't read it: ask.** Return `"ask"` straight away if the command has an unclosed quote, or contains `$(`, a backtick, `<`, `>` or a newline anywhere, even inside quotes.
2. **Split it.** Cut the command into parts at `&&`, `||`, `;`, `|` and `&`. A separator inside quoted text doesn't count: `git commit -m "fix; rm old"` is one part. Ignore empty parts.
3. **Match whole words.** A rule matches a part when the part's first words are the rule's words. `git status` matches `git status --short` but not `git statusx`.
4. **Strictest answer wins.** If any part matches a deny rule, return `"deny"`. Otherwise, if any part matches an ask rule, or matches no rule at all, return `"ask"`. Return `"allow"` only when every part is allowed. An empty command returns `"ask"`.

The starter already splits a command into words for you.
