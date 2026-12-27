# Write a brief with a finish line

Fill in `BRIEF` for a function an agent will write: `apply_discount(total_cents, percent)`.

What the salon wants: take `percent` off a total. Amounts are whole cents. When the exact answer has half a cent, round it **up**. A 100% discount makes the total 0.

Fill in four fields:

- `goal`: one sentence. It can't be empty.
- `acceptance`: a list of examples, each `((total_cents, percent), expected)`. For example, 25% off $40.00 is `((4000, 25), 3000)`.
- `files_allowed`: the files the agent may change. Between 1 and 3 names.
- `out_of_scope`: a list of things the agent must not do. At least one.

**How it's checked:** your examples run against one correct version and three wrong ones. Every example must pass on the correct version, and each wrong version must fail at least one example. The wrong versions are:

1. **Percent as cents:** subtracts the percent as if it were cents, so 25% off 4000 gives 3975.
2. **Rounds down:** drops any part of a cent. Work out an example where half a cent is left over.
3. **Ignores 100%:** returns the full price when the discount is 100%.
