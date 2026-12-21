"""Unit tests for Single Number."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.bit_manipulation.single_number import single_number


class TestSingleNumber(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(single_number([2, 2, 1],), 1)

    def test_case_2(self) -> None:
        self.assertEqual(single_number([4, 1, 2, 1, 2],), 4)

    def test_case_3(self) -> None:
        self.assertEqual(single_number([1],), 1)

    def test_case_4(self) -> None:
        self.assertEqual(single_number([-3, -3, 7],), 7)

    def test_case_5(self) -> None:
        self.assertEqual(single_number([0, 99, 0],), 99)

if __name__ == "__main__":
    unittest.main()
