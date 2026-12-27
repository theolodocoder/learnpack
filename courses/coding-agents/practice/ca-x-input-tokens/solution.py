def input_tokens(turns):
    """Return the total input tokens sent over a whole session."""
    total = history = 0
    for new_input, output in turns:
        history += new_input
        total += history
        history += output
    return total
