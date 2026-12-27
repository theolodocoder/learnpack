from solution import check_doc

NAMES = ["Context", "Goals", "Non-goals", "Design", "Alternatives", "Risks", "Success measures"]


def doc(names):
    return "# Waiting list\n\n" + "\n\n".join(f"## {name}\nSome text." for name in names)


def test_a_complete_doc_passes():
    got = check_doc(doc(NAMES))
    assert got == [], f"Every section has text, but you reported {got}"
    got = check_doc(doc(["Cost", *reversed(NAMES)]))
    assert got == [], f"Order does not matter and extra sections are fine, but you reported {got}"


def test_missing_sections_are_listed_in_order():
    got = check_doc(doc(["Risks", "Context"]))
    want = ["Goals", "Non-goals", "Design", "Alternatives", "Success measures"]
    assert got == want, f"Expected {want}, got {got}"
    assert check_doc("") == NAMES, "An empty document is missing every section"


def test_an_empty_section_is_reported():
    text = doc(NAMES).replace("## Risks\nSome text.", "## Risks\n\n### Technical\n   ")
    got = check_doc(text)
    assert got == ["Risks"], f"Risks has only a blank line and a smaller heading, so expected ['Risks'], got {got}"


def test_heading_case_and_extra_spaces_are_ignored():
    got = check_doc(doc(["  CONTEXT ", "goals", "NON-GOALS", "design", "Alternatives  ", "rIsKs", "success Measures"]))
    assert got == [], f"Only the case and the spaces differ, but you reported {got}"


def test_a_similar_heading_does_not_count():
    got = check_doc(doc(["Context", "Non-goals", "Design ideas", "Alternatives", "Risks", "Success measures"]))
    assert got == ["Goals", "Design"], f"'Non-goals' is not 'Goals' and 'Design ideas' is not 'Design', got {got}"


def test_text_after_a_new_title_belongs_to_the_title():
    got = check_doc(doc(NAMES[:-1]) + "\n\n## Success measures\n\n# Appendix\nNotes.")
    assert got == ["Success measures"], f"'# Appendix' ends the section before it has any text, got {got}"
