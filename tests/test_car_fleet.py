"""Unit tests for Car Fleet."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.stacks.car_fleet import car_fleet


class TestCarFleet(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(car_fleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]), 3)

    def test_case_2(self) -> None:
        self.assertEqual(car_fleet(10, [3], [3]), 1)

    def test_case_3(self) -> None:
        self.assertEqual(car_fleet(100, [0, 2, 4], [4, 2, 1]), 1)

    def test_case_4(self) -> None:
        self.assertEqual(car_fleet(10, [0, 4, 2], [2, 1, 3]), 1)

    def test_case_5(self) -> None:
        self.assertEqual(car_fleet(10, [], []), 0)

if __name__ == "__main__":
    unittest.main()
