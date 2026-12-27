import hashlib


def ring_hash(text) -> int:
    """A position on the ring, the same in every run. Do not change."""
    return int(hashlib.sha256(text.encode()).hexdigest()[:8], 16)


class HashRing:
    """Maps keys to servers so that adding a server moves few keys."""

    def __init__(self, servers, vnodes=100):
        self.vnodes = vnodes
        # TODO: keep the points sorted by position
        for server in servers:
            self.add(server)

    def add(self, server):
        """Put a server's points on the ring."""
        # TODO

    def remove(self, server):
        """Take a server's points off the ring."""
        # TODO

    def lookup(self, key) -> str:
        """The server of the first point at or after the key's position."""
        # TODO
        return ""


ring = HashRing(["db1", "db2", "db3"])
print(ring.lookup("event-42"))   # want one of db1, db2, db3
