def paginate(items, page, size):
    """Return one page of items. Pages are numbered from 1."""
    if page < 1:
        raise ValueError("page starts at 1")
    start = (page - 1) * size
    return items[start : start + size]
