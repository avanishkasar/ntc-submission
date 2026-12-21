"""Unit tests for K Closest Points to Origin."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.heap.k_closest_points import k_closest_sorted


class TestKClosestPoints(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(k_closest_sorted([[1, 3], [-2, 2]], 1), [[-2, 2]])

    def test_case_2(self) -> None:
        self.assertEqual(k_closest_sorted([[3, 3], [5, -1], [-2, 4]], 2), [[-2, 4], [3, 3]])

    def test_case_3(self) -> None:
        self.assertEqual(k_closest_sorted([[0, 0]], 1), [[0, 0]])

    def test_case_4(self) -> None:
        self.assertEqual(k_closest_sorted([[1, 1], [2, 2]], 0), [])

    def test_case_5(self) -> None:
        self.assertEqual(k_closest_sorted([[0, 1], [1, 0], [2, 2]], 2), [[0, 1], [1, 0]])

if __name__ == "__main__":
    unittest.main()
