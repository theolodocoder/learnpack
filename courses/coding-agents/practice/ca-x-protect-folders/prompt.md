# Write a hook that blocks an edit

A hook is a small program your agent tool runs before an action. In all three tools in this course's table, exit code 2 blocks the action. Write the decision part: `pre_tool_use(event, protected)`, which returns `(exit_code, message)`.

> **Note:** this is a teaching model, not a security boundary. A shell command such as `sed -i` can change the same file without using the edit tool, so shell commands need their own rule. The check in CI is the one that holds.

- `event` is a dictionary such as `{"tool": "edit", "path": "migrations/1.sql"}`. `tool` is `"edit"`, `"write"` or `"read"`. The path uses `/` and is relative to the repo's top folder.
- `protected` is a list of folders, such as `["migrations"]`. They have no final slash.

**Rules:**

- `"read"` is always allowed.
- `"edit"` and `"write"` are blocked when the path is a protected folder or anything inside one.
- Tidy the path first, so `src/../migrations/1.sql` counts as `migrations/1.sql`. `posixpath.normpath` does this.
- `migrations_doc.md` only starts with the same letters, so it's allowed.
- When blocked, return `2` and a message that contains the path exactly as it appears in the event. When allowed, return `(0, "")`.

```python
pre_tool_use({"tool": "edit", "path": "migrations/1.sql"}, ["migrations"])
# (2, "Blocked: migrations/1.sql is protected. Ask a person to change it.")
```
