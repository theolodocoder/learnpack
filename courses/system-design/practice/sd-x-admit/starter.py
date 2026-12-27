def admit(requests, capacity) -> list[str]:
    """Ids of the requests to serve, most important first, at most capacity of them."""
    # TODO: put them in order of priority, then cut the list
    return []


print(admit([{"id": "a", "priority": "low"}, {"id": "b", "priority": "critical"},
             {"id": "c", "priority": "normal"}], 2))   # want ['b', 'c']
