# Make repeats harmless

Chiamaka presses Pay on a train. The request reaches Seatly, the card is charged, and the train enters a tunnel before the answer comes back. The app shows an error, so Chiamaka presses Pay again. Without protection, that is two charges and an angry email. Networks lose answers every day, so any action that matters will sometimes be sent twice.

## A timeout does not tell you what happened

```text
1. client --- X    server            the request was lost: nothing happened
2. client ----->   server crashes    perhaps half of it happened
3. client  X----   server            it happened, and the answer was lost
```

From the client's side these three look the same. If it does not retry, case 1 loses a sale. If it does, case 3 charges twice. The way out is to make a retry harmless.

An action is **idempotent** when doing it twice has the same effect as doing it once. "Set the title to Jazz night" is. "Add 500 to the balance" is not.

Some HTTP methods are defined that way. `GET`, `PUT` (replace this thing) and `DELETE` can be repeated. `POST` (create something) makes no such promise, so that is where you need help. The definition does not write your code for you, though: a `GET` handler that changes data is a bug.

## Idempotency keys

The client creates one random key for each action the user means to take, and sends it with every try.

```text
POST /bookings
Idempotency-Key: 6f1c-77aa-...
{"seat_id": 118}
```

The server keeps a table of keys with the answer it gave.

| Situation | Server does |
|---|---|
| Key not seen | do the work, save key + request + answer |
| Key seen, same request | return the saved answer |
| Key seen, different request | reject it, because the client has a bug |

Create the key when the checkout page opens, not inside the function that sends the request. A new key for each try protects nothing.

**Why not use a hash of the request as the key?** Because two identical requests can both be meant. Someone who orders one ticket and then orders one more wants two. Only the client knows whether this is a retry or a new order. Amazon gives the same reason for preferring an id supplied by the caller.

## Save the key together with the work

The booking and the key must be committed in **one transaction**.

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE bookings (id INTEGER PRIMARY KEY, seat_id INTEGER UNIQUE)")
db.execute("CREATE TABLE idempotency_keys (key TEXT PRIMARY KEY, booking_id INTEGER)")

def book(key, seat_id):
    row = db.execute("SELECT booking_id FROM idempotency_keys WHERE key = ?", (key,)).fetchone()
    if row:
        return row[0]                      # a repeat: same answer, no new work
    with db:                               # both inserts, or neither
        booking_id = db.execute("INSERT INTO bookings (seat_id) VALUES (?)", (seat_id,)).lastrowid
        db.execute("INSERT INTO idempotency_keys VALUES (?, ?)", (key, booking_id))
    return booking_id

print(book("k1", 118), book("k1", 118))                          # 1 1
print(db.execute("SELECT COUNT(*) FROM bookings").fetchone())    # (1,)
```

If they were saved separately, a crash in between would leave a booking without a key, and the retry would book again.

Two copies of the same request can also arrive **at the same time**, and both find no key. The `PRIMARY KEY` on `key` stops the second insert, and its whole transaction rolls back. Catch that error, read the saved answer and return it.

This sketch leaves out the check for a changed request and the expiry. You will add both in the exercise.

## When the work is at another company

You cannot put a card charge in your database transaction. Do this instead:

1. In a transaction, save the booking as `pending` with its key.
2. Call the payment provider and pass **the same key** on every try. Stripe and most other providers accept one.
3. In a transaction, mark the booking `paid`.

If you crash after step 2, a background job finds old `pending` bookings and asks the provider what happened to that key, or repeats the charge with the same key. That is safe because the provider will not charge the same key twice.

Learn the details of your provider. Stripe's API v1 saves the first answer for a key, **including a 500 error**, and replays it. It may remove keys once they are at least 24 hours old, and after that the same key counts as new. Its v2 API retries failed work instead of replaying the failure.

## The same problem from the other side

Providers send you **webhooks**: HTTP calls that say "payment 81 succeeded". They retry when they do not hear back, so the same event can arrive twice. Store the event's id in a table with a unique column, in the same transaction as the change it causes. If the insert fails because the id is already there, answer 200 and do nothing.

## Common mistakes

- **A new key for every retry.** The server sees different actions and does them all.
- **Saving the key before or after the work, in its own transaction.** A crash in between either blocks the retry or repeats the work.
- **Ignoring a changed request.** Returning the old answer hides a client bug. Reject it.
- **Deleting keys too early.** Keep them longer than the longest possible retry.

## Remember

- A timeout means "unknown", not "failed".
- One key per intended action, created once and reused on every retry.
- Save the key and the result in the same transaction as the work.
- Pass the key on to other services, and remember the ids of the webhooks you receive.
