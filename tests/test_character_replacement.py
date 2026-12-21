"""Unit tests for Longest Repeating Character Replacement."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.sliding_window.character_replacement import character_replacement


class TestCharacterReplacement(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(character_replacement('ABAB', 2), 4)

    def test_case_2(self) -> None:
        self.assertEqual(character_replacement('AABABBA', 1), 4)

    def test_case_3(self) -> None:
        self.assertEqual(character_replacement('AAAA', 0), 4)

    def test_case_4(self) -> None:
        self.assertEqual(character_replacement('ABCD', 0), 1)

    def test_case_5(self) -> None:
        self.assertEqual(character_replacement('', 2), 0)

if __name__ == "__main__":
    unittest.main()
