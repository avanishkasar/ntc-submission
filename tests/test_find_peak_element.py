"""Unit tests for Find Peak Element."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.binary_search.find_peak_element import find_peak_element


class TestFindPeakElement(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(find_peak_element([1, 2, 3, 1],), 2)

    def test_case_2(self) -> None:
        self.assertEqual(find_peak_element([1, 2, 1, 3, 5, 6, 4],) in (1, 5), True)

    def test_case_3(self) -> None:
        self.assertEqual(find_peak_element([10],), 0)

    def test_case_4(self) -> None:
        self.assertEqual(find_peak_element([3, 2, 1],), 0)

    def test_case_5(self) -> None:
        self.assertEqual(find_peak_element([1, 2, 3],), 2)

if __name__ == "__main__":
    unittest.main()
