# Decide outside the model

Kasuwa's helper is a language model that can ask to use tools. The model only asks. This function decides, and it never trusts the model's word.

```python
def gate(call: dict, user: dict, tools: dict, approved: bool = False) -> str: ...
```

```python
call = {"tool": "refund", "args": {"account": "amina", "order": 41}}
user = {"id": "amina", "scopes": ["orders:read", "orders:refund"]}
tools = {
    "get_order": {"scope": "orders:read", "args": ["account", "order"], "needs_approval": False},
    "refund": {"scope": "orders:refund", "args": ["account", "order"], "needs_approval": True},
}
```

`user` comes from the logged-in session. `approved` is `True` when the person has pressed a confirm button.

Return `"deny"` if any of these is true:

1. The tool isn't in `tools`.
2. The names in `args` aren't exactly the tool's `"args"`: one is missing, or there's an extra one. Order doesn't matter.
3. The user doesn't have the tool's `"scope"`.
4. `args["account"]` isn't the user's own id. Every tool takes an `account`.

Otherwise return `"ask"` if the tool needs approval and `approved` is `False`, and `"run"` if not. Approval never turns a `"deny"` into anything else.

## Example

```python
gate({"tool": "get_order", "args": {"account": "amina", "order": 41}}, user, tools)  # 'run'
gate({"tool": "get_order", "args": {"account": "tunde", "order": 42}}, user, tools)  # 'deny'
gate(call, user, tools)                 # 'ask'
gate(call, user, tools, approved=True)  # 'run'
```
