def gate(call: dict, user: dict, tools: dict, approved: bool = False) -> str:
    """Return "run", "ask" or "deny" for a tool call the model asked for."""
    # TODO: deny unknown tools, wrong arguments, missing scopes and other people's accounts
    # TODO: ask when the tool needs approval and the user hasn't given it
    return "run"


if __name__ == "__main__":
    print(gate({"tool": "delete_everything", "args": {}}, {"id": "amina", "scopes": []}, {}))  # want deny
