"""Unit tests for Permutations."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.backtracking.permutations import permute_sorted


class TestPermutations(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(permute_sorted([1, 2, 3],), [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]])

    def test_case_2(self) -> None:
        self.assertEqual(permute_sorted([0, 1],), [[0, 1], [1, 0]])

    def test_case_3(self) -> None:
        self.assertEqual(permute_sorted([1],), [[1]])

    def test_case_4(self) -> None:
        self.assertEqual(permute_sorted([],), [[]])

if __name__ == "__main__":
    unittest.main()
