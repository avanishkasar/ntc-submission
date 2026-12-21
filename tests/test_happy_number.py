"""Unit tests for Happy Number."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.math_geometry.happy_number import is_happy


class TestHappyNumber(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(is_happy(19,), True)

    def test_case_2(self) -> None:
        self.assertEqual(is_happy(2,), False)

    def test_case_3(self) -> None:
        self.assertEqual(is_happy(1,), True)

    def test_case_4(self) -> None:
        self.assertEqual(is_happy(7,), True)

    def test_case_5(self) -> None:
        self.assertEqual(is_happy(4,), False)

if __name__ == "__main__":
    unittest.main()
