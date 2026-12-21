"""Unit tests for Rotate Array."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.arrays.rotate_array import rotate_array


class TestRotateArray(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(rotate_array([1, 2, 3, 4, 5, 6, 7], 3), [5, 6, 7, 1, 2, 3, 4])

    def test_case_2(self) -> None:
        self.assertEqual(rotate_array([-1, -100, 3, 99], 2), [3, 99, -1, -100])

    def test_case_3(self) -> None:
        self.assertEqual(rotate_array([1], 5), [1])

    def test_case_4(self) -> None:
        self.assertEqual(rotate_array([1, 2], 0), [1, 2])

    def test_case_5(self) -> None:
        self.assertEqual(rotate_array([1, 2, 3], 6), [1, 2, 3])

if __name__ == "__main__":
    unittest.main()
