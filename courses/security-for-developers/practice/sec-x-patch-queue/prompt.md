# Put the patches in order

You have deadlines. Now make the list the team works from.

```python
def patch_queue(findings: list[dict], today: date) -> list[str]: ...
```

Each finding has an `"id"`, the date it was `"found"`, and `"days"` to fix it (`None` means next upgrade). It's due on `found` plus `days`.

Return one line per finding:

| Situation | Line |
|---|---|
| due date is before today | `"<id> overdue <n>d"`, where n is the days since it was due |
| due today or later | `"<id> due <n>d"`, where n is the days left (0 for today) |
| `days` is `None` | `"<id> next upgrade"` |

Order: earliest due date first, which puts overdue items at the top. Findings with no deadline go last. Items with the same due date, and items with no deadline, keep the order they came in.

## Example

```python
from datetime import date
findings = [
    {"id": "WEB-1", "found": date(2026, 12, 1), "days": 60},
    {"id": "LIB-7", "found": date(2026, 12, 1), "days": None},
    {"id": "VPN-3", "found": date(2026, 12, 20), "days": 3},
]
patch_queue(findings, date(2026, 12, 27))  # ['VPN-3 overdue 4d', 'WEB-1 due 34d', 'LIB-7 next upgrade']
```
