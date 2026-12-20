"""Unit tests for Counting Bits."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.bit_manipulation.counting_bits import count_bits


class TestCountingBits(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(count_bits(2,), [0, 1, 1])

    def test_case_2(self) -> None:
        self.assertEqual(count_bits(5,), [0, 1, 1, 2, 1, 2])

    def test_case_3(self) -> None:
        self.assertEqual(count_bits(0,), [0])

    def test_case_4(self) -> None:
        self.assertEqual(count_bits(1,), [0, 1])

    def test_case_5(self) -> None:
        self.assertEqual(count_bits(8,), [0, 1, 1, 2, 1, 2, 2, 3, 1])

if __name__ == "__main__":
    unittest.main()
