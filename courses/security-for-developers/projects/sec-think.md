## Goal

Threat model an app you built, on one page, and ship the first fix. Use any app of your own. If you don't have one, use the invoice feature of Kasuwa: a trader logs in, creates an invoice, uploads a receipt and shares a link with a customer.

## Requirements

One file, `THREATS.md`, in the app's repo, with:

1. A diagram with every part of the feature, arrows for data, and trust boundaries marked. ASCII or a photo is fine.
2. Five threats. Each says who does what, and what they gain.
3. A decision for each: fix, remove the feature, hand it over, or accept. An accepted risk has a name and a date.
4. The first fix, done, with a test that fails without it.

## Step by step

1. **Pick one feature**, not the whole app. Choose one that takes input from people you don't know. (5 minutes)
2. **Draw it.** Start with the browser or phone and follow the data until it stops moving. Include outside services such as email or payments. (10 minutes)
3. **Mark the boundaries.** Draw a line wherever data goes from less trusted to more trusted.
4. **Ask at each crossing:** who are you, are you allowed, is this input valid, would we notice abuse? Write down anything without a clear answer. (15 minutes)
5. **Choose five.** Put first the ones that are easy to do and hurt the most.
6. **Decide on each one**, then build the fix for the first. Write its test first and see it fail.

Write threats as sentences someone could act on:

| Too vague | Useful |
|---|---|
| "Hackers" | "A logged-in trader changes the ID in the address and reads another trader's invoice" |
| "Bad uploads" | "Someone uploads a 5 GB file and fills the disk" |

## Check yourself

- Show the page to someone who doesn't know the app. Can they explain the feature back to you from the diagram?
- Does every arrow that starts in a browser have an answer to "are you allowed?"
- Is at least one threat about a logged-in user? Many pages list only outsiders.
- Remove your fix for a moment. Does the test fail?

## Stretch goals

- Swap pages with a friend and find one threat the other person missed.
- Add a "Threats" line to your pull request template, so new features get the four questions.
