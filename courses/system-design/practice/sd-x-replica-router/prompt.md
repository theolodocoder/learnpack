# Choose the primary or a replica

The primary numbers every write: 1, 2, 3 and so on. A replica's **position** is the last write it has copied. Build the router that decides where a read goes.

- `Router(replica_positions)`: a dict such as `{"r1": 40, "r2": 42}`. Your monitoring code keeps changing this dict, so keep the same dict and look at it on every call. Do not copy it.
- `record_write(user, position)`: this user's write got this position. Positions for one user may be reported out of order, so remember the highest.
- `choose(user, needs_fresh=False) -> str`: returns `"primary"` or a replica's name.

Rules for `choose`:

1. If `needs_fresh` is true, return `"primary"`.
2. A replica is usable if its position is **at or above** the user's highest recorded write. A user with no recorded write can use any replica.
3. Among usable replicas, return the one with the highest position. If two are equal, return the name that comes first alphabetically.
4. If no replica is usable, return `"primary"`.

```python
positions = {"r1": 40, "r2": 42}
router = Router(positions)
router.choose("ada")            # "r2"
router.record_write("ada", 43)
router.choose("ada")            # "primary"
positions["r1"] = 43            # r1 caught up
router.choose("ada")            # "r1"
```

Rule 3 keeps the exercise predictable. A real router would spread reads over all usable replicas.
