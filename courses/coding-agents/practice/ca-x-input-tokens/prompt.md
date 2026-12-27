# Count what a long session sends

A model keeps nothing between requests, so the tool sends the whole conversation again every time. Write `input_tokens(turns)`, which returns the total number of input tokens sent in a session.

`turns` is a list of `(new_input, output)` pairs: the tokens you and your tools add in that turn, and the tokens the model writes back.

The input for one turn is that turn's `new_input` plus **everything** from earlier turns, both input and output. Add up the input of every turn.

```python
input_tokens([(100, 50), (30, 10)])
# turn 1 sends 100
# turn 2 sends 100 + 50 + 30 = 180
# total: 280
```

An empty session returns `0`. The last turn's output is never sent back, so it doesn't count.

This simple model leaves out the tool's own instructions, automatic summaries and caching.
