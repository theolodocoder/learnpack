Find the cause of a real bug, prove it with a failing test, and fix it where every caller benefits.

## Choose your bug

- **Your own repo:** something you or a user has noticed.
- **An open-source project:** a small issue labelled "bug" that you can reproduce. Read its contributing guide first, including any rules about AI. Don't open a pull request with code you haven't read and tested.
- **The Chairtime sample below:** three small Python files with a real bug. No agent or account needed.

## Requirements

- A test that fails because of the bug, committed **before** the fix.
- At least three possible causes, each with the evidence that ruled it in or out.
- A fix at the root cause.
- Test output from before and after.

## Steps

1. Reproduce the bug with the smallest input you can.
2. Turn that into a test. Run it, watch it fail, save the output, and commit the test.
3. List three possible causes. Ask the agent for them if you're using one, and tell it not to change any code. For each cause, write what you'd see if it were true.
4. Run the checks. Cross off what the evidence rules out.
5. List every caller of the function you're about to change.
6. Fix the cause. Run all the tests. Save the output.
7. Write `BUG.md`: what was reported, the causes you ruled out and why, the real cause, and why the fix belongs where you put it.

## The Chairtime sample

Make a new folder with these three files:

`pricing.py`

```python
"""Money helpers. Every amount is a whole number of cents."""


def format_cents(cents):
    """Turn 129950 into "$1,299.50"."""
    return f"${cents // 100:,}.{cents % 100:02d}"


def apply_discount(total_cents, percent):
    """Take percent off. Half a cent rounds up."""
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return (total_cents * (100 - percent) + 50) // 100
```

`bookings.py`

```python
"""Bookings for one day. Times are minutes after midnight: 540 is 9:00."""


def overlaps(a, b):
    return a["start"] < b["end"] and b["start"] < a["end"]


def add_booking(bookings, new):
    """Add a booking, unless the stylist is already busy then."""
    for old in bookings:
        if old["stylist"] == new["stylist"] and overlaps(old, new):
            raise ValueError("slot taken")
    bookings.append(new)


def free_slots(bookings, stylist, opens, closes):
    """Return the stylist's free (start, end) gaps for the day."""
    slots = []
    free_from = opens
    for booking in bookings:
        if booking["stylist"] != stylist:
            continue
        if booking["start"] > free_from:
            slots.append((free_from, booking["start"]))
        free_from = booking["end"]
    if free_from < closes:
        slots.append((free_from, closes))
    return slots


def next_free(bookings, stylist, minutes, opens, closes):
    """Return the first start time with room for the job, or None."""
    for start, end in free_slots(bookings, stylist, opens, closes):
        if end - start >= minutes:
            return start
    return None


def day_page(bookings, stylist, opens, closes):
    """Return one line of text per free slot."""
    lines = []
    for start, end in free_slots(bookings, stylist, opens, closes):
        lines.append(f"{start // 60}:{start % 60:02d} to {end // 60}:{end % 60:02d}")
    return lines
```

`test_chairtime.py`

```python
import unittest

from bookings import add_booking, day_page, free_slots, next_free
from pricing import apply_discount, format_cents


def booking(stylist, start, end):
    return {"stylist": stylist, "start": start, "end": end}


class PricingTests(unittest.TestCase):
    def test_formats_cents(self):
        self.assertEqual(format_cents(129950), "$1,299.50")

    def test_discount(self):
        self.assertEqual(apply_discount(4000, 25), 3000)

    def test_discount_rounds_half_a_cent_up(self):
        self.assertEqual(apply_discount(45, 10), 41)

    def test_discount_rejects_a_bad_percent(self):
        with self.assertRaises(ValueError):
            apply_discount(4000, 150)


class BookingTests(unittest.TestCase):
    def setUp(self):
        self.day = [booking("Rudo", 540, 600), booking("Rudo", 720, 780)]

    def test_rejects_an_overlap(self):
        with self.assertRaises(ValueError):
            add_booking(self.day, booking("Rudo", 570, 630))

    def test_back_to_back_is_allowed(self):
        add_booking(self.day, booking("Rudo", 600, 660))
        self.assertEqual(len(self.day), 3)

    def test_free_slots(self):
        self.assertEqual(free_slots(self.day, "Rudo", 540, 1020), [(600, 720), (780, 1020)])

    def test_next_free(self):
        self.assertEqual(next_free(self.day, "Rudo", 180, 540, 1020), 780)

    def test_day_page(self):
        self.assertEqual(day_page(self.day, "Rudo", 540, 1020), ["10:00 to 12:00", "13:00 to 17:00"])


if __name__ == "__main__":
    unittest.main()
```

Then save the starting point. Project 4 uses the same tag:

```bash
git init
git add pricing.py bookings.py test_chairtime.py
git commit -m "Chairtime sample"
git tag start
python -m unittest      # 9 tests, all passing
```

**The bug report, from Wanjiru:** "Yesterday a customer booked Rudo for 13:00 to 14:00. Later somebody else booked her for 9:00 to 10:00. The page then said she was free from 9:00 to 13:00, and again from 10:00 to 17:00. It also offered 9:00 as her next free hour. She was busy at 9:00!"

All nine tests pass, so the tests have a gap as well.

## An agent's fix to judge

An agent was given that report and suggested this patch. Save it as `agent-fix.diff`. Try it **after** you've committed your failing test, on its own branch:

```diff
diff --git a/bookings.py b/bookings.py
index 88d880b..af60f41 100644
--- a/bookings.py
+++ b/bookings.py
@@ -38,6 +38,7 @@ def next_free(bookings, stylist, minutes, opens, closes):
 
 def day_page(bookings, stylist, opens, closes):
     """Return one line of text per free slot."""
+    bookings = sorted(bookings, key=lambda booking: booking["start"])
     lines = []
     for start, end in free_slots(bookings, stylist, opens, closes):
         lines.append(f"{start // 60}:{start % 60:02d} to {end // 60}:{end % 60:02d}")
```

```bash
git switch -c try-agent-fix start
git apply agent-fix.diff
python -m unittest
```

The nine original tests stay green. Read the bug report again and check **both** complaints. Is this the cause or a symptom? Write your answer in `BUG.md`, then go back to your own branch and make your fix.

## Check yourself

- Take your fix out for a moment. Does your test fail again?
- Does every function that uses the fixed code now give the right answer?
- Did your fix change a list that belongs to the caller?

## Stretch goals

- Write a test that would have caught this on day one. Which edge from "Write tests that catch wrong code" does it use?
- Add a commit that brings the bug back, with three harmless commits before it and three after. Then find it with `git bisect run`.
