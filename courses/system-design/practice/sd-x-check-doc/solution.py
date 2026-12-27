SECTIONS = ["Context", "Goals", "Non-goals", "Design", "Alternatives", "Risks", "Success measures"]


def check_doc(markdown) -> list[str]:
    """Names of required sections that are missing or empty."""
    current, with_text = None, set()
    for line in markdown.splitlines():
        if line.startswith("## "):
            current = line[3:].strip().lower()
        elif line.startswith("# "):
            current = None
        elif line.strip() and not line.startswith("###"):
            with_text.add(current)
    return [name for name in SECTIONS if name.lower() not in with_text]
