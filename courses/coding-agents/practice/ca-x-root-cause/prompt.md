# Fix the cause, not the caller

The salon now sells a hair unit for `$1,299.50`, and the cart crashed on the comma. An agent patched `cart_total` and closed the ticket. `deposit` and `price_label` still crash, because all three rely on `parse_price`.

Fix the root cause so that every caller works.

- `parse_price(text)` returns whole cents. It must accept thousands commas: `parse_price("$1,299.50")` is `129950`.
- Prices that worked before must still work: `"$35"` is `3500` and `"35.5"` is `3550`.
- `cart_total(prices)` adds up a list of price texts, in cents.
- `deposit(price)` is 20% of the price in cents, with any part of a cent dropped.
- `price_label(price)` returns text such as `"129950 cents"`.

Then remove the patch in `cart_total`, since it no longer does anything. The tests check only results, so that last step is up to you.
