# Refuse a save based on old data

Two organisers can open the same event page and both press Save. Write `save_with_version(db, event_id, description, expected_version) -> bool`, so the second save cannot silently erase the first.

```sql
CREATE TABLE event_pages (
    event_id INTEGER PRIMARY KEY, description TEXT NOT NULL, version INTEGER NOT NULL)
```

Rules:

- If the row's `version` equals `expected_version`, save the new `description`, increase `version` by 1, commit, and return `True`.
- If the version is different, or the event does not exist, change nothing and return `False`.
- Check and change in one step. In one test, another organiser saves right after any `SELECT` you run with `db.execute`.
- Leave no open transaction when you return.

```python
# the row is (1, "Doors at 6", version 3)
save_with_version(db, 1, "Doors at 7", expected_version=3)   # True, version is now 4
save_with_version(db, 1, "Doors at 8", expected_version=3)   # False, still "Doors at 7"
```
