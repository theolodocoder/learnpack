**Goal:** when an organiser publishes an event, a short AI summary appears on its page a little later. Publishing must never wait for the AI or fail because of it, and the bill must have a ceiling.

You need no AI account. The supplied fake behaves like a provider on a busy day.

## The supplied provider: `fake_llm.py`

```python
"""A pretend AI provider: slow, rate limited, sometimes overloaded, and it counts the bill."""
import random


class Overloaded(Exception):
    """529: the provider is busy. Try again later."""


class RateLimited(Exception):
    """429: too many tokens this minute. Wait retry_after seconds."""

    def __init__(self, retry_after):
        super().__init__(f"rate limited, retry after {retry_after:.0f} s")
        self.retry_after = retry_after


class SpendCapReached(Exception):
    """429 with no retry time: the monthly cap is used up. Retrying will not help."""


def count_tokens(text):
    """A rough count: one token per 4 characters. Real providers count exactly."""
    return max(1, len(text) // 4)


class FakeLLM:
    """complete() returns (text, input tokens, output tokens) or raises an error above."""

    def __init__(self, clock, seed=1, overload_rate=0.2, tokens_per_minute=5_000, token_cap=1_000_000):
        self.clock, self.rng = clock, random.Random(seed)
        self.overload_rate = overload_rate
        self.tokens_per_minute = tokens_per_minute
        self.token_cap = token_cap
        self.window, self.used_in_window = 0, 0
        self.calls = self.input_tokens = self.output_tokens = 0

    def complete(self, prompt, max_tokens=100):
        self.calls += 1
        needed = count_tokens(prompt) + max_tokens
        if self.input_tokens + self.output_tokens + needed > self.token_cap:
            raise SpendCapReached("monthly spend cap reached")
        minute = int(self.clock() // 60)
        if minute != self.window:
            self.window, self.used_in_window = minute, 0
        if self.used_in_window + needed > self.tokens_per_minute:
            raise RateLimited(retry_after=(minute + 1) * 60 - self.clock())
        if self.rng.random() < self.overload_rate:
            raise Overloaded("529 overloaded")
        text = f"Summary: {' '.join(prompt.split()[:20])}"[:max_tokens * 4]
        used_in, used_out = count_tokens(prompt), count_tokens(text)
        self.used_in_window += used_in + used_out
        self.input_tokens += used_in
        self.output_tokens += used_out
        return text, used_in, used_out
```

See how it behaves before you design around it. Save this as `demo_llm.py` and run it:

```python
from fake_llm import FakeLLM, Overloaded, RateLimited, SpendCapReached

now = 0
llm = FakeLLM(clock=lambda: now, seed=1, tokens_per_minute=400, token_cap=600)
for i in range(12):
    try:
        text, used_in, used_out = llm.complete("Jazz night at Freedom Park. Doors open at 6 pm. " * 5)
        print(i, "ok", used_in, used_out)
    except (Overloaded, RateLimited, SpendCapReached) as error:
        print(i, type(error).__name__, error)
        now += getattr(error, "retry_after", 1)
```

You will see successes, an overload, a rate limit with a waiting time, and finally a spending cap that never goes away.

## Part 1: the design (one page)

1. A diagram: publish request, tables, worker, AI provider.
2. The states of a summary (for example `waiting`, `ready`, `unavailable`) and what the event page shows in each one.
3. What the worker does for each of the three errors. They need three different answers.
4. The monthly cost for 2,000 new events a day, 1,200 input tokens and 120 output tokens each. Use example prices of $1 (input) and $5 (output) per million tokens, then look up a real price and do it again, with the link and the date.
5. The limits: a daily number of summaries per organiser, and a monthly cap. What happens at each?

## Part 2: the build

- `publish_event(db, organiser_id, title, description)` saves the event and its summary job in one transaction and returns at once.
- `run_once(db, llm, clock)` claims one job and handles it. Call it in a loop from your tests, with a fake clock. No threads and no real sleeping.
- `event_page(db, event_id)` returns the title, the description, and the summary or the fallback: the first 150 characters of the description.

Rules:

- Start from your `JobQueue` from the exercise. Add a `run_at` column so that a failed job can wait.
- `Overloaded`: try again later with a growing wait, up to 4 attempts, then use the fallback for good.
- `RateLimited`: not before `retry_after` seconds. This does not count as a failed attempt.
- `SpendCapReached`: do not retry. Stop claiming jobs until someone changes a setting.
- Running the same job twice must not call the AI twice if the first call succeeded and was saved.
- If the description changes, the old summary must not stay.

## Plan

1. Run the demo, then write part 1.
2. Build `publish_event` and `event_page` with no worker. The page must already work.
3. Add `run_once` for the successful case, then the errors one at a time, each with a test.
4. Add the daily limit per organiser.
5. Run 50 events through it and print the calls, the tokens and the cost.

## Check yourself

- At the example prices the monthly cost is **$108**.
- `publish_event` works with an `llm` that always fails, because it never touches it.
- With `overload_rate=1`, every event page still shows a fallback and the number of calls stops growing.
- With `overload_rate=0` and 50 events, there are 50 calls and 50 summaries. If a rate limit gets in the way, there are more calls, and still one saved summary for each event.
- After `SpendCapReached`, running the worker 100 more times makes no more calls.

## Stretch goals

- Reuse a saved summary when two events have exactly the same description.
- Use half-price batch processing for a one-off job: summarising 50,000 old events. Say what it costs and how long the organiser waits.
