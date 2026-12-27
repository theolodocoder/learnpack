import hashlib
from bisect import bisect_left


def ring_hash(text) -> int:
    """A position on the ring, the same in every run. Do not change."""
    return int(hashlib.sha256(text.encode()).hexdigest()[:8], 16)


class HashRing:
    """Maps keys to servers so that adding a server moves few keys."""

    def __init__(self, servers, vnodes=100):
        self.vnodes = vnodes
        self.points = []   # sorted (position, server)
        for server in servers:
            self.add(server)

    def add(self, server):
        """Put a server's points on the ring."""
        self.points += [(ring_hash(f"{server}#{i}"), server) for i in range(self.vnodes)]
        self.points.sort()

    def remove(self, server):
        """Take a server's points off the ring."""
        self.points = [point for point in self.points if point[1] != server]

    def lookup(self, key) -> str:
        """The server of the first point at or after the key's position."""
        if not self.points:
            raise LookupError("the ring has no servers")
        index = bisect_left(self.points, (ring_hash(key), ""))
        return self.points[index % len(self.points)][1]   # past the end wraps to the start
