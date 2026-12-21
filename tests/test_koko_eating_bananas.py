"""Unit tests for Koko Eating Bananas."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.binary_search.koko_eating_bananas import min_eating_speed


class TestKokoEatingBananas(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(min_eating_speed([3, 6, 7, 11], 8), 4)

    def test_case_2(self) -> None:
        self.assertEqual(min_eating_speed([30, 11, 23, 4, 20], 5), 30)

    def test_case_3(self) -> None:
        self.assertEqual(min_eating_speed([30, 11, 23, 4, 20], 6), 23)

    def test_case_4(self) -> None:
        self.assertEqual(min_eating_speed([1], 1), 1)

    def test_case_5(self) -> None:
        self.assertEqual(min_eating_speed([10], 5), 2)

if __name__ == "__main__":
    unittest.main()
