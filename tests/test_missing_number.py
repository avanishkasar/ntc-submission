"""Unit tests for Missing Number."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.arrays.missing_number import missing_number


class TestMissingNumber(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(missing_number([3, 0, 1],), 2)

    def test_case_2(self) -> None:
        self.assertEqual(missing_number([0, 1],), 2)

if __name__ == "__main__":
    unittest.main()
