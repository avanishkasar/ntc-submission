"""Unit tests for Combination Sum."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.backtracking.combination_sum import combination_sum


class TestCombinationSum(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(combination_sum([2, 3, 6, 7], 7), [[2, 2, 3], [7]])

    def test_case_2(self) -> None:
        self.assertEqual(combination_sum([2, 3, 5], 8), [[2, 2, 2, 2], [2, 3, 3], [3, 5]])

    def test_case_3(self) -> None:
        self.assertEqual(combination_sum([2], 1), [])

    def test_case_4(self) -> None:
        self.assertEqual(combination_sum([1], 1), [[1]])

    def test_case_5(self) -> None:
        self.assertEqual(combination_sum([3, 4], 7), [[3, 4]])

if __name__ == "__main__":
    unittest.main()
