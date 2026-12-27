class Cache:
    """Keeps loader results for ttl seconds."""

    def __init__(self, loader, ttl, clock):
        self.loader = loader
        self.ttl = ttl
        self.clock = clock
        self.entries = {}   # key -> (value, expires_at)

    def get(self, key):
        """The cached value, or a freshly loaded one."""
        if key in self.entries:   # not "is the value truthy": None is a real answer
            value, expires_at = self.entries[key]
            if self.clock() < expires_at:
                return value
        value = self.loader(key)
        self.entries[key] = (value, self.clock() + self.ttl)
        return value

    def invalidate(self, key):
        """Forget one key."""
        self.entries.pop(key, None)
