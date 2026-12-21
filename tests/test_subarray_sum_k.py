"""Unit tests for Subarray Sum Equals K."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.arrays.subarray_sum_k import subarray_sum


class TestSubarraySumK(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(subarray_sum([1, 1, 1], 2), 2)

    def test_case_2(self) -> None:
        self.assertEqual(subarray_sum([1, 2, 3], 3), 2)

    def test_case_3(self) -> None:
        self.assertEqual(subarray_sum([1, -1, 0], 0), 3)

    def test_case_4(self) -> None:
        self.assertEqual(subarray_sum([0, 0, 0], 0), 6)

    def test_case_5(self) -> None:
        self.assertEqual(subarray_sum([], 0), 0)

if __name__ == "__main__":
    unittest.main()
