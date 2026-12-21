"""Unit tests for Daily Temperatures."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.stacks.daily_temperatures import daily_temperatures


class TestDailyTemperatures(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73],), [1, 1, 4, 2, 1, 1, 0, 0])

    def test_case_2(self) -> None:
        self.assertEqual(daily_temperatures([30, 40, 50, 60],), [1, 1, 1, 0])

    def test_case_3(self) -> None:
        self.assertEqual(daily_temperatures([30, 60, 90],), [1, 1, 0])

    def test_case_4(self) -> None:
        self.assertEqual(daily_temperatures([90, 80, 70],), [0, 0, 0])

    def test_case_5(self) -> None:
        self.assertEqual(daily_temperatures([],), [])

if __name__ == "__main__":
    unittest.main()
