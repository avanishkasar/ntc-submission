"""Unit tests for Palindromic Substrings."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.strings.palindromic_substrings import count_substrings


class TestPalindromicSubstrings(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(count_substrings('abc',), 3)

    def test_case_2(self) -> None:
        self.assertEqual(count_substrings('aaa',), 6)

    def test_case_3(self) -> None:
        self.assertEqual(count_substrings('a',), 1)

    def test_case_4(self) -> None:
        self.assertEqual(count_substrings('',), 0)

    def test_case_5(self) -> None:
        self.assertEqual(count_substrings('racecar',), 10)

if __name__ == "__main__":
    unittest.main()
