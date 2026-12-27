**Goal:** a `checkout` function that works with a payment provider that times out, fails, and sometimes charges the card without telling you. No run may charge twice.

Use Python and its standard library. Copy the two files below into your repository exactly as they are. You write `checkout.py`.

## The supplied provider: `fake_payments.py`

```python
"""A payment provider that misbehaves on purpose. Standard library only."""
import random


class PaymentTimeout(Exception):
    """No answer in time. The card may or may not have been charged."""


class PaymentServerError(Exception):
    """The provider failed before charging. Trying again is safe."""


class CardDeclined(Exception):
    """The bank said no. Trying again will not help."""


class FakePayments:
    """charge() works about half the time. The same seed gives the same failures."""

    def __init__(self, seed, failure_rate=0.5):
        self.rng = random.Random(seed)
        self.failure_rate = failure_rate
        self.charges = []   # every real charge: (key, amount_kobo, card)
        self.results = {}   # key -> (request, receipt)
        self.calls = 0

    def charge(self, key, amount_kobo, card):
        """Charge once per key. Returns a receipt or raises one of the errors above."""
        self.calls += 1
        request = (amount_kobo, card)
        if key in self.results and self.results[key][0] != request:
            raise ValueError("this key was used for a different charge")
        if card == "declined":
            raise CardDeclined("card declined")

        trouble = None
        if self.rng.random() < self.failure_rate:
            trouble = self.rng.choice(["error", "timeout_before", "timeout_after"])
        if trouble == "error":
            raise PaymentServerError("503 from the provider")
        if trouble == "timeout_before":
            raise PaymentTimeout("no answer (and no charge)")

        if key not in self.results:
            self.charges.append((key, *request))
            self.results[key] = (request, {"receipt": f"r-{len(self.charges)}", "amount_kobo": amount_kobo})
        if trouble == "timeout_after":
            raise PaymentTimeout("no answer (but the card WAS charged)")
        return self.results[key][1]

    def find(self, key):
        """The receipt for a key, or None if it was never charged. Always works."""
        return self.results[key][1] if key in self.results else None
```

About half of the calls fail. In a third of the failures the card **was** charged. As with real providers, sending the same key again never charges twice.

## The supplied check: `check_checkout.py`

```python
"""Runs 1,000 bad days. Fails if a customer is charged twice or a booking disagrees with the money."""
import random
import sqlite3

from checkout import PRICE_KOBO, checkout, create_tables
from fake_payments import FakePayments


class Clock:
    now = 0.0

    def __call__(self):
        return self.now

    def sleep(self, seconds):
        self.now += seconds


paid = 0
for seed in range(1000):
    db, provider, clock, rng = sqlite3.connect(":memory:"), FakePayments(seed, failure_rate=0.8), Clock(), random.Random(seed)
    create_tables(db)

    def press_pay(key, user_id, seat_id, card="visa"):
        started = clock()
        result = checkout(db, provider, key=key, user_id=user_id, seat_id=seat_id, card=card,
                          clock=clock, sleep=clock.sleep, rng=rng)
        assert clock() - started <= 10, f"seed {seed}: the customer waited {clock() - started:.1f} s"
        return result

    # The customer presses Pay four times with the same key. Then a rival wants the same seat.
    results = [press_pay("order-1", 7, 1) for _ in range(4)]
    rival = press_pay("order-2", 8, 1)
    final = results[-1]["status"]
    rows = db.execute("SELECT user_id, status FROM bookings WHERE seat_id = 1").fetchall()
    assert len(provider.charges) <= 1, f"seed {seed}: charged {len(provider.charges)} times"
    assert all(charge[1] == PRICE_KOBO for charge in provider.charges), f"seed {seed}: wrong amount"
    assert rival["status"] == "refused", f"seed {seed}: the seat was offered to a second buyer"
    assert rows == [(7, final)], f"seed {seed}: the customer was told {final!r}, the database says {rows}"
    if final == "paid":
        assert len(provider.charges) == 1, f"seed {seed}: marked paid without a charge"
        receipts = {r["receipt"] for r in results if r["status"] == "paid"}
        assert len(receipts) == 1, f"seed {seed}: repeats gave different receipts {receipts}"
        paid += 1

    # A declined card is refused, and the seat goes back on sale.
    declined = press_pay("order-3", 9, 2, card="declined")
    assert declined["status"] == "refused", f"seed {seed}: declined card gave {declined}"
    left = db.execute("SELECT COUNT(*) FROM bookings WHERE seat_id = 2").fetchone()[0]
    assert left == 0, f"seed {seed}: the declined booking still blocks seat 2"

print(f"No double charges in 1,000 runs. {paid} ended as paid, {1000 - paid} are still pending.")
```

## What to write: `checkout.py`

- `PRICE_KOBO = 500_000`. Every seat has the same price here.
- `create_tables(db)` creates your tables, including `bookings` with at least the columns `user_id`, `seat_id` and `status`. Create no users and no seats: the check uses ids directly.
- `checkout(db, provider, *, key, user_id, seat_id, card, clock, sleep, rng) -> dict`

`checkout` returns a dict with a `status`:

| `status` | Meaning | Also |
|---|---|---|
| `"paid"` | charged and booked | `"receipt"`, the text from the provider |
| `"pending"` | the provider gave no clear answer; the seat stays held | |
| `"refused"` | the seat is taken or the card was declined, nothing was charged | |

Rules:

1. Hold the seat with a `pending` booking in a short transaction **before** calling the provider. A unique constraint on the seat decides who wins.
2. Never have a transaction open while calling the provider.
3. Send the same key on every try. Retry `PaymentTimeout` and `PaymentServerError` with backoff and full jitter, at most 3 tries per call of `checkout`, and never wait longer than 10 seconds in total.
4. Do not retry `CardDeclined`. Delete the pending booking so that the seat is free again, and return `"refused"`.
5. If the tries run out, leave the booking `pending`. The card may have been charged, so the seat must not go to anyone else.
6. Calling `checkout` again with the same key continues a pending booking, or returns the stored receipt of a paid one without calling the provider.
7. Another key for a held seat gives `"refused"` without calling the provider.

## Plan

1. Read `fake_payments.py`. Find the line where the card is charged and the customer is not told.
2. Write the tables and the "already paid" and "seat taken" paths. Test them with `failure_rate=0`.
3. Add the charge, then the retries. Reuse your code from the retry exercise.
4. Run `python3 check_checkout.py`.
5. Add a token bucket in front: at most 5 checkouts per user per minute. Write a small test for it. Apply it before anything else happens.

## Check yourself

- `check_checkout.py` ends with "No double charges in 1,000 runs". A few dozen runs should still be pending, because this provider fails 80% of the time in the check.
- Now break it on purpose. Use a new key for each try, such as `f"{key}-{n}"`, and run the check again. It must report a double charge. If it does not, your function is not doing what you think.
- Explain to someone why rule 5 is right even though it keeps a seat off sale.

## Stretch goals

- Write `settle_pending(db, provider)`, the background job that asks `provider.find(key)` about old pending bookings and marks each one paid or frees its seat. In real life, wait first: a slow charge may still be on its way.
- Add a retry budget shared by all checkouts, and count the calls to the provider with and without it when `failure_rate=1`.
