# From four answers to a deadline

Turn CISA's June 2026 table into a function.

```python
def patch_deadline(exposed: bool, in_kev: bool, automatable: bool, total_control: bool) -> int | None: ...
```

Return the number of days to fix the flaw, or `None` for "at the next upgrade".

| In KEV | Automatable | Total control | Exposed | Not exposed |
|---|---|---|---|---|
| yes | yes | yes | 3 | 3 |
| yes | yes | no | 3 | 14 |
| yes | no | yes | 3 | 14 |
| yes | no | no | 14 | 14 |
| no | yes | yes | 3 | 60 |
| no | yes | no | 14 | 60 |
| no | no | yes | 14 | `None` |
| no | no | no | 60 | `None` |

You can copy the table into a dict or look for a pattern in it. Both are fine.

## Example

```python
patch_deadline(True, True, False, False)   # 14
patch_deadline(True, True, True, False)    # 3
patch_deadline(False, False, False, True)  # None
```
