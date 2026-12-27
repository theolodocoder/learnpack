# Is one database machine enough?

Write `fits_one_node(peak_tps, measured_tps, headroom=0.5) -> bool`.

- `peak_tps`: the transactions per second you expect at peak.
- `measured_tps`: what a benchmark reached on a machine like yours.
- `headroom`: the share of the measured number you are willing to use. `0.5` means "plan to use at most half", which leaves room for growth and for queries heavier than the benchmark's.

Return `True` when `peak_tps` is **at or below** `measured_tps × headroom`, otherwise `False`.

```python
fits_one_node(120, 2700)          # True:  120 is below 1350
fits_one_node(1400, 2700)         # False: 1400 is above 1350
fits_one_node(1400, 2700, 0.8)    # True:  1400 is below 2160
```
