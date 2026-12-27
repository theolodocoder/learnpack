import tempfile
from pathlib import Path

from solution import safe_path

ROOT = Path(tempfile.gettempdir()) / "kasuwa-exercise"  # nothing is created on disk
BASE = ROOT / "uploads"


def rejects(user_path):
    try:
        got = safe_path(BASE, user_path)
    except ValueError:
        return
    raise AssertionError(f"{user_path!r} should raise ValueError, got {got}")


def test_a_normal_file_is_allowed():
    got = safe_path(BASE, "receipt.png")
    assert got == BASE.resolve() / "receipt.png", f"want the full path inside uploads, got {got}"


def test_subfolders_and_harmless_dots_are_allowed():
    got = safe_path(BASE, "2026/../2026/dec/a.png")
    assert got == BASE.resolve() / "2026" / "dec" / "a.png", f"this ends up inside uploads, got {got}"


def test_climbing_out_is_rejected():
    for user_path in ("../config.txt", "a/../../config.txt", "../../../../etc/passwd"):
        rejects(user_path)


def test_absolute_paths_are_rejected():
    rejects("/etc/passwd")


def test_a_sibling_folder_with_a_similar_name_is_rejected():
    rejects("../uploads-secret/key.txt")


def test_the_folder_itself_is_rejected():
    for user_path in ("", ".", "a/.."):
        rejects(user_path)
