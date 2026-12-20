"""Unit tests for Move Zeroes."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.two_pointers.move_zeroes import move_zeroes


class TestMoveZeroes(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(move_zeroes([0, 1, 0, 3, 12],), [1, 3, 12, 0, 0])

    def test_case_2(self) -> None:
        self.assertEqual(move_zeroes([0],), [0])

    def test_case_3(self) -> None:
        self.assertEqual(move_zeroes([1, 2, 3],), [1, 2, 3])

    def test_case_4(self) -> None:
        self.assertEqual(move_zeroes([0, 0, 1],), [1, 0, 0])

    def test_case_5(self) -> None:
        self.assertEqual(move_zeroes([],), [])

if __name__ == "__main__":
    unittest.main()
