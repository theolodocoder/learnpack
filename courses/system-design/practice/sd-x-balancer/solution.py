class Balancer:
    """Takes turns between healthy servers. Fails open when none is healthy."""

    def __init__(self, servers):
        self.servers = list(servers)
        self.healthy = {name: True for name in self.servers}
        self.position = 0

    def set_health(self, name, ok):
        """Mark one server healthy or unhealthy."""
        self.healthy[name] = ok

    def pick(self) -> str:
        """The server for the next request."""
        count = len(self.servers)
        fail_open = not any(self.healthy.values())
        for step in range(count):
            index = (self.position + step) % count
            name = self.servers[index]
            if fail_open or self.healthy[name]:
                self.position = (index + 1) % count
                return name
