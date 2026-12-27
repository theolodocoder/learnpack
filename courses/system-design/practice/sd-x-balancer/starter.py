class Balancer:
    """Takes turns between healthy servers. Fails open when none is healthy."""

    def __init__(self, servers):
        self.servers = list(servers)
        # TODO: remember each server's health and the current position

    def set_health(self, name, ok):
        """Mark one server healthy or unhealthy."""
        # TODO

    def pick(self) -> str:
        """The server for the next request."""
        # TODO: take the next healthy server, or fail open
        return self.servers[0]


b = Balancer(["a", "b", "c"])
print([b.pick() for _ in range(4)])   # want ['a', 'b', 'c', 'a']
