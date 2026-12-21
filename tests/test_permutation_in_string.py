"""Unit tests for Permutation in String."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.sliding_window.permutation_in_string import check_inclusion


class TestPermutationInString(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(check_inclusion('ab', 'eidbaooo'), True)

    def test_case_2(self) -> None:
        self.assertEqual(check_inclusion('ab', 'eidboaoo'), False)

    def test_case_3(self) -> None:
        self.assertEqual(check_inclusion('adc', 'dcda'), True)

    def test_case_4(self) -> None:
        self.assertEqual(check_inclusion('hello', 'ooolleoooleh'), False)

    def test_case_5(self) -> None:
        self.assertEqual(check_inclusion('a', 'a'), True)

if __name__ == "__main__":
    unittest.main()
