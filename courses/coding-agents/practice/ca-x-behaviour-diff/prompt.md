# Compare old and new behaviour

A refactor should change how code is written and nothing about what it does. Write `behaviour_diff(old, new, inputs)` to check that.

- `old` and `new` are two versions of a function.
- `inputs` is a list of argument tuples. Call each version with `old(*args)` and `new(*args)`.

Return the list of argument tuples where the two versions behave differently, in the same order as `inputs`.

**What counts as different:**

- They return different values.
- One raises an exception and the other returns, whatever the returned value is.
- Both raise, but different exception **types**. The message doesn't matter.

If both return equal values, or both raise the same type, that input is fine. Your function must not crash when a version raises.

```python
behaviour_diff(lambda x: x // 2, lambda x: x / 2, [(4,), (5,)])   # [(5,)]
```
