def input_tokens(turns):
    """Return the total input tokens sent over a whole session."""
    # TODO: keep a running history and add it to every turn
    return sum(new_input for new_input, output in turns)
