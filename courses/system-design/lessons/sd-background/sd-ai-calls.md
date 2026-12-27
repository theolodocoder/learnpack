# Design around a slow, expensive AI call

Seatly adds "Ask about this event", answered by an AI model. In the demo it is lovely. In the first week answers take eight seconds, the provider refuses requests on Friday evening, and one user's script runs up a bill of several hundred dollars. The model itself worked well. The design around it was missing.

## A familiar kind of dependency

A **large language model** (LLM) is called over the network like a payment provider. From the outside it is slow, limited, paid per use, and sometimes down. You already have the tools.

| Problem | From this course |
|---|---|
| Takes seconds | background job, or stream the answer |
| Refuses when busy | timeout, backoff, retry budget |
| Same questions again and again | cache |
| One user sends too much | rate limit per user |
| Down for an hour | a fallback decided in advance |

One new thing: the same input can give a different answer, and the answer can be wrong. So never let an AI answer change bookings or money without a check by ordinary code or a person.

## Limits count tokens too

Models read and write **tokens**, pieces of text of a few characters each. Providers limit requests per minute **and** tokens per minute. You can be well inside one limit and over the other: ten requests with a whole contract in each use more than a thousand short questions.

Count both in your own limiter. Set a maximum answer length on every call, because without one a single answer can be very long.

When you are refused, the reason matters. On Claude's API (documentation read in December 2026):

- **429 with `retry-after`**: over the rate limit. Wait that long, then retry.
- **429 without it, because the monthly spending cap is reached**: retrying fails until the cap changes. Stop and use the fallback.
- **529**: the service is overloaded. Back off and try once or twice.

The official SDK already retries twice, so do not wrap it in another loop. OpenAI's documentation adds that failed requests can count towards your per-minute limit, so fast retries make things worse.

## Is somebody waiting?

**Someone is waiting:** **stream** the answer, which means showing words as they arrive. The total time is the same, but the first words come quickly. An error can arrive halfway, after the response has started with 200, so the page must handle a broken-off answer.

**Nobody is waiting:** make it a job. Summaries for new events can take a minute without anyone noticing. For large amounts, both Anthropic and OpenAI sell **batch** processing at half the normal price if you accept results within 24 hours. Summarising 50,000 reviews overnight belongs there.

## Work out the cost before launch

```text
cost = calls × (input tokens × input price + output tokens × output price)
```

Prices are per million tokens. The ones here are **round examples**, not real prices. Take real ones from your provider's pricing page.

```python
IN_PRICE, OUT_PRICE = 1.00, 5.00                  # example dollars per million tokens
calls = 5_000 * 30                                # 5,000 a day for 30 days
per_call = (1_500 * IN_PRICE + 200 * OUT_PRICE) / 1_000_000
print(per_call, round(calls * per_call, 2))       # 0.0025 375.0
```

$375 a month. Three things change it:

- **Output usually costs several times more per token than input.** Here 200 output tokens cost $0.001, and 1,500 input tokens cost $0.0015. Ask for short answers.
- **Saved answers cost nothing.** If 60% of questions about an event repeat, saving answers cuts $375 to $150.
- **A smaller model** is often good enough and much cheaper. Test it on real questions first.

Providers also offer **prompt caching**: input that starts with exactly the same text as an earlier call is charged at a lower rate. Put the parts that never change, such as instructions, first, and the user's question last.

Then set limits that hold when something goes wrong: a number of calls per user per day, and a monthly cap in the provider's console with an alert well before it.

## Saved answers need care

Cache by event and question, and clear the answers when the event changes. Otherwise the assistant keeps giving last week's door time. Never save an answer that contains one user's private data under a key that other users share. Never save a fallback or an error.

## Decide the fallback

The booking flow must work with the AI switched off. For the feature itself, choose one of these in advance:

1. a saved answer, perhaps a little old
2. a smaller or different model
3. a fixed text: "See the event page for details"
4. hide the feature

```text
question --> saved? --yes--> show it
              | no
              v
          budget left? --no--> fallback
              | yes
              v
          call the AI --fails--> fallback   (do not save this)
              | ok
              v
          save, show
```

Put a switch in your settings that turns the feature off without a deployment. You will want it when costs or answers go wrong on a Saturday.

## Common mistakes

- **Calling the AI inside the booking request.** Its bad day becomes your bad day.
- **Retrying a spending cap.** It cannot succeed, and the queue behind it grows.
- **Limiting requests and forgetting tokens.** A few huge prompts use up the whole limit.
- **Hiding every exception behind the fallback.** Bugs then look like "the AI is busy" for months. Catch only the errors you planned for.

## Remember

- An AI call is a slow, limited, paid dependency.
- Someone waiting: stream. Nobody waiting: queue it, or use a batch at half price.
- Work out the monthly cost before launch, and cap each user.
- Decide the fallback, and keep the main flow independent.
