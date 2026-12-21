"""Unit tests for Reverse Bits."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.bit_manipulation.reverse_bits import reverse_bits


class TestReverseBits(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(reverse_bits(43261596,), 964176192)

    def test_case_2(self) -> None:
        self.assertEqual(reverse_bits(4294967293,), 3221225471)

    def test_case_3(self) -> None:
        self.assertEqual(reverse_bits(0,), 0)

    def test_case_4(self) -> None:
        self.assertEqual(reverse_bits(1,), 2147483648)

    def test_case_5(self) -> None:
        self.assertEqual(reverse_bits(2147483648,), 1)

if __name__ == "__main__":
    unittest.main()
