class Router:
    """Sends reads to a replica unless that would hide the user's own write."""

    def __init__(self, replica_positions):
        self.replica_positions = replica_positions
        # TODO: remember each user's highest write

    def record_write(self, user, position):
        """Note that this user's write has this position."""
        # TODO

    def choose(self, user, needs_fresh=False) -> str:
        """'primary' or the name of a replica that has this user's writes."""
        # TODO: follow the four rules
        return ""


positions = {"r1": 40, "r2": 42}
router = Router(positions)
print(router.choose("ada"))   # want r2
router.record_write("ada", 43)
print(router.choose("ada"))   # want primary
