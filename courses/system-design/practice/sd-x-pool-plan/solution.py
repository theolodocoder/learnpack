def pool_plan(servers, pool_size, max_connections, reserved, query_ms) -> dict:
    """Total connections, whether they fit, and the most queries per second they allow."""
    total = servers * pool_size
    return {
        "total": total,
        "fits": total <= max_connections - reserved,
        "max_qps": total * 1000 / query_ms,
    }
