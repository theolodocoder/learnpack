def pool_plan(servers, pool_size, max_connections, reserved, query_ms) -> dict:
    """Total connections, whether they fit, and the most queries per second they allow."""
    # TODO: work out the three values
    return {"total": 0, "fits": None, "max_qps": 0.0}


print(pool_plan(servers=2, pool_size=5, max_connections=100, reserved=10, query_ms=20))
# want {'total': 10, 'fits': True, 'max_qps': 500.0}
