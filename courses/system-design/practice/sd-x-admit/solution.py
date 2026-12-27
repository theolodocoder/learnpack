RANK = {"critical": 0, "normal": 1, "low": 2}


def admit(requests, capacity) -> list[str]:
    """Ids of the requests to serve, most important first, at most capacity of them."""
    # sorted() is stable: requests with equal rank stay in arrival order.
    ordered = sorted(requests, key=lambda request: RANK[request["priority"]])
    return [request["id"] for request in ordered[:capacity]]
