def paginate(items, page, size):
    """Return one page of items. Pages are numbered from 1."""
    # TODO: trace page 1 by hand, then page 0
    start = page * size
    return items[start : start + size]
