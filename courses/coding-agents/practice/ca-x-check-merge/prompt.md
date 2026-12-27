# Write a test that catches four bugs

This time you write the test, and we run it against good and bad code.

`merge_intervals(intervals)` takes a list of `(start, end)` tuples, such as bookings in minutes, and returns a **new** list of tuples, sorted by start, with overlapping ones joined. Intervals that only touch are joined too. The list passed in must not change.

```python
merge_intervals([(1, 3), (2, 5)])   # [(1, 5)]
merge_intervals([(1, 2), (2, 4)])   # [(1, 4)]   they touch at 2
merge_intervals([])                 # []
```

Write `check(merge_intervals)`. It receives one version of the function and uses `assert` to test it. It should finish quietly for correct code and raise `AssertionError` for wrong code.

**Your check must pass a correct version and catch each of these:**

1. **Doesn't sort:** assumes the list already arrives in order.
2. **Misses touching intervals:** leaves `(1, 2)` and `(2, 4)` apart.
3. **Loses a longer earlier interval:** when a short one sits inside a long one, it keeps the short one's end.
4. **Changes the caller's list:** the answer is right, but the list you passed in is different afterwards.

Work out every expected value by hand from the rules above.
