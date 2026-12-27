def first_block(steps: list[str], controls: list[str], stops: dict[str, list[str]]) -> int | None:
    """Return the index of the first step stopped by a switched-on control, or None."""
    # TODO: go through the steps in order
    # TODO: for each step, ask whether any switched-on control stops it
    return -1


if __name__ == "__main__":
    steps = ["phishing email", "log in with stolen password", "copy data out"]
    stops = {"passkeys": ["log in with stolen password"]}
    print(first_block(steps, ["passkeys"], stops))  # want 1
