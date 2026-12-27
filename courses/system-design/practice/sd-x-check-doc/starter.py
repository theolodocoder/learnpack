SECTIONS = ["Context", "Goals", "Non-goals", "Design", "Alternatives", "Risks", "Success measures"]


def check_doc(markdown) -> list[str]:
    """Names of required sections that are missing or empty."""
    # TODO: go through the lines and note which sections have text
    return []


print(check_doc("# Waiting list\n\n## Context\nShows sell out.\n\n## GOALS\n\n## Design\nOne table."))
# want ['Goals', 'Non-goals', 'Alternatives', 'Risks', 'Success measures']
