# Find paths that no longer exist

An instruction file that names deleted files sends the agent looking for them. Write `stale_refs(text, files)`.

- `text` is the content of an `AGENTS.md`.
- `files` is a list of every file path in the repo, such as `"src/pricing.py"`.

Return the paths mentioned in `text` that don't exist, each one once, in the order they first appear, written as they appear in the text.

**Which text counts as a path:** something between single backticks that has no spaces, doesn't contain `://`, and either contains a `/` or ends in `.py`, `.md`, `.toml`, `.json`, `.yml` or `.sql`. So `pytest -q` and `pytest` are not paths.

**When a path exists:** it's in `files`, or it's a folder with at least one file under it. A folder may be written with or without the final slash: `src/` and `src/api` both work. `src/ap` is not a folder just because `src/api/` is.

```python
text = "Prices live in `src/pricing.py`. Run `pytest -q`. See `docs/old.md`."
stale_refs(text, ["src/pricing.py"])   # ["docs/old.md"]
```
