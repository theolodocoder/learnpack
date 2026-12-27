# Choose how to do the task

Write `choose_mode(task)`. It returns how you should do the work: `"by_hand"`, `"pair"` or `"delegate"`.

`task` is a dictionary with three keys:

- `learning`: `True` when the point of the task is that you learn the skill.
- `blast_radius`: `"low"` or `"high"`. How much damage a mistake could do.
- `can_verify`: `True` when you can check the result cheaply.

**Rules, in this order:**

1. If `learning` is true, return `"by_hand"`, whatever the other values are.
2. If `blast_radius` is `"high"`, return `"pair"`, even when you can check the result.
3. If you can't check the result, return `"pair"`.
4. Otherwise return `"delegate"`.

```python
choose_mode({"learning": False, "blast_radius": "low", "can_verify": True})
# "delegate"
```
