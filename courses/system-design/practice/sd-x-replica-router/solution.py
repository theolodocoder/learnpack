class Router:
    """Sends reads to a replica unless that would hide the user's own write."""

    def __init__(self, replica_positions):
        self.replica_positions = replica_positions
        self.last_write = {}   # user -> highest position

    def record_write(self, user, position):
        """Note that this user's write has this position."""
        self.last_write[user] = max(position, self.last_write.get(user, 0))

    def choose(self, user, needs_fresh=False) -> str:
        """'primary' or the name of a replica that has this user's writes."""
        if needs_fresh:
            return "primary"
        needed = self.last_write.get(user, 0)
        usable = [name for name, position in self.replica_positions.items() if position >= needed]
        if not usable:
            return "primary"
        return min(usable, key=lambda name: (-self.replica_positions[name], name))
