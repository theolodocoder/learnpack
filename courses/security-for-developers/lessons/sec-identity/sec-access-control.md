# Access control: the number one web risk

Amina opens invoice 41 in Kasuwa. The address is `/invoices/41`. She's curious, changes it to `/invoices/42`, and sees Tunde's invoice with his bank details. She used no hacking tool. She was logged in and the page worked. The code never asked whether 42 was hers.

This kind of bug is called broken access control, and OWASP ranked it first in its Top 10:2025. This version of it, changing an ID to reach someone else's object, is often called **IDOR** (insecure direct object reference).

## Logged in is not the same as allowed

Two separate questions come with each request:

| Question | Name | If the answer is no |
|---|---|---|
| Who are you? | Authentication | 401, please log in |
| May you do this, to this item? | Authorization | 403 or 404 |

Login code usually gets lots of care. The second question is easy to forget because nothing looks broken without it: the owner sees their invoice and every demo passes.

```python
invoices = {41: {"owner": "amina", "total": 12000},
            42: {"owner": "tunde", "total": 90000}}

def get_invoice(user, invoice_id):       # the bug
    if user is None:
        return None
    return invoices.get(invoice_id)

print(get_invoice("amina", 42))  # {'owner': 'tunde', 'total': 90000}
```

The fix is one more condition, on the server, on every request:

```python
def get_invoice(user, invoice_id):
    invoice = invoices.get(invoice_id)
    if user is None or invoice is None or invoice["owner"] != user:
        return None
    return invoice

print(get_invoice("amina", 41))  # {'owner': 'amina', 'total': 12000}
print(get_invoice("amina", 42))  # None
```

With a database, put the owner in the query itself, so the wrong row never leaves it:

```
SELECT * FROM invoices WHERE id = ? AND owner = ?
```

The user's ID must come from the session. If it comes from the URL, a form field or the request body, an attacker just changes that too.

## "Not yours" should look like "not found"

If a missing invoice gives 404 and someone else's gives 403, an attacker can count your invoices. For private items, answer 404 in both cases. Where people already know an item exists, such as a shared team folder, 403 with a clear message is kinder.

## Things that aren't access control

- **Hiding the button.** The visitor can send the request without your page.
- **Hard-to-guess IDs.** Random IDs such as UUIDs make guessing harder. They still leak through shared links, logs, emails and other API answers. Use them if you like, and keep the ownership check.
- **A check on the page but not on the API.** The browser page and the mobile app often call the same endpoint. The check belongs there.

## Deny by default

Write down what's allowed and refuse everything else. Then a new role or a typo leads to a refusal, which someone reports, and never to a leak, which nobody reports.

```python
ALLOWED = {"owner": {"read", "edit", "delete"}, "viewer": {"read"}}

def can(role, action):
    return action in ALLOWED.get(role, set())

print(can("viewer", "read"))    # True
print(can("viewer", "edit"))    # False
print(can("intern", "read"))    # False
print(can("owner", "export"))   # False
```

Put the rule in **one** function and call it from every route. When each route has its own `if`, one of them will be wrong, and you'll have to hunt for it. Many frameworks have a place for this: policies, guards, permission classes.

The rule covers more than reading. Check edits, deletes, file downloads, exports, search results and background jobs too. Watch for fields as well: if a trader can send `{"role": "admin"}` when updating their profile and your code saves every field, they've just promoted themselves. List the fields a user may change.

## Test as the wrong user

A test that logs in as the owner passes with the bug and without it. The useful test logs in as someone else:

```python
def test_other_user_gets_nothing():
    assert get_invoice("tunde", 41) is None

test_other_user_gets_nothing()
print("ok")  # ok
```

Write one for each endpoint that takes an ID. A good habit is to give every test two users from the start, so the second is always there to try.

> **Try it:** in an app **you own**, make two accounts. Log in as the first and copy the address of something private. Open it as the second.

## Common mistakes

- **Taking the user ID from the request.** `?user=41` proves nothing. Use the session.
- **Checking the parent and forgetting the child.** You check that the project is yours, then load comment 77 without checking that it belongs to that project.
- **An admin role that skips every rule.** Support staff may need to read invoices. They rarely need to delete them. Give each role what the job needs.

## Remember

- On every request, on the server: is this user allowed to do this, to this item?
- Deny anything you haven't listed.
- One function holds the rule. Every route calls it.
- Test as the wrong user. The owner's test can't catch this bug.
