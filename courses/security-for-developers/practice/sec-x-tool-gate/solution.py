def gate(call: dict, user: dict, tools: dict, approved: bool = False) -> str:
    """Return "run", "ask" or "deny" for a tool call the model asked for."""
    tool = tools.get(call["tool"])
    args = call["args"]
    if tool is None or set(args) != set(tool["args"]):
        return "deny"
    if tool["scope"] not in user["scopes"] or args["account"] != user["id"]:
        return "deny"
    if tool["needs_approval"] and not approved:
        return "ask"
    return "run"
