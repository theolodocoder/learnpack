from solution import weakened_tests

OLD = """
import unittest

def test_first():
    assert 1 == 1
    assert 2 == 2

class Prices(unittest.TestCase):
    def test_second(self):
        self.assertEqual(1, 1)
        self.assertRaises(ValueError, int, "x")
"""


def check(new, want, old=OLD):
    got = weakened_tests(old, new)
    assert got == want, f"Expected {want}, got {got}"


def test_unchanged_tests_are_fine():
    check(OLD, [])


def test_reports_removed_tests_in_old_file_order():
    check("x = 1\n", [("test_first", "removed"), ("test_second", "removed")])


def test_reports_newly_skipped_tests():
    new = OLD.replace("    def test_second", "    @unittest.skip('flaky')\n    def test_second")
    check(new, [("test_second", "skipped")])
    check(new, [], old=new)


def test_reports_fewer_asserts_of_both_kinds():
    new = OLD.replace("    assert 2 == 2\n", "").replace("        self.assertEqual(1, 1)\n", "")
    check(new, [("test_first", "fewer asserts"), ("test_second", "fewer asserts")])


def test_ignores_added_tests():
    check(OLD + "\ndef test_third():\n    pass\n", [])
