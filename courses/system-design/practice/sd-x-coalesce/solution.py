def coalesce(requests, loader) -> dict:
    """Answer every waiting request with one load per distinct key."""
    results = {}   # key -> result, shared by every request for that key
    for _, key in requests:
        if key in results:
            continue
        try:
            results[key] = {"ok": True, "value": loader(key)}
        except Exception as error:
            results[key] = {"ok": False, "error": str(error)}
    return {request_id: results[key] for request_id, key in requests}
