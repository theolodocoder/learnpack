class Cache:
    """Keeps loader results for ttl seconds."""

    def __init__(self, loader, ttl, clock):
        self.loader = loader
        self.ttl = ttl
        self.clock = clock
        # TODO: somewhere to keep each value and when it expires

    def get(self, key):
        """The cached value, or a freshly loaded one."""
        # TODO: answer from the cache when the entry is still valid
        return self.loader(key)

    def invalidate(self, key):
        """Forget one key."""
        # TODO


cache = Cache(lambda key: print("loading", key) or f"event {key}", ttl=60, clock=lambda: 0)
cache.get(1)
cache.get(1)   # want "loading 1" printed only once in total
