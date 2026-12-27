# Check that a design doc is complete

Write `check_doc(markdown) -> list[str]`. It returns the names of the required sections that are missing or empty, in this order:

```python
SECTIONS = ["Context", "Goals", "Non-goals", "Design", "Alternatives", "Risks", "Success measures"]
```

Rules:

- A section starts with a line that begins with `## ` followed by its name. Ignore upper and lower case, and spaces at the ends of the line. The rest of the line must match the whole name: `## Non-goals` is not `Goals`, and `## Design ideas` is not `Design`.
- It ends at the next line that begins with `# ` or `## `, or at the end of the text.
- A section is empty if it has no text. Blank lines do not count as text, and neither do smaller headings (lines that begin with `###`).
- Return the names as they are spelled in `SECTIONS`. A complete doc gives `[]`.
- Extra sections are fine, and the sections may come in any order.

The tests have no code blocks or repeated sections.

```python
check_doc("# Waiting list\n\n## Context\nShows sell out.\n\n## GOALS\n\n## Design\nOne table.")
# ["Goals", "Non-goals", "Alternatives", "Risks", "Success measures"]
```

This checks structure only. A person still has to judge whether the design is any good.
