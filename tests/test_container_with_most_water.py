"""Unit tests for Container With Most Water."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.two_pointers.container_with_most_water import max_area


class TestContainerWithMostWater(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7],), 49)

    def test_case_2(self) -> None:
        self.assertEqual(max_area([1, 1],), 1)

    def test_case_3(self) -> None:
        self.assertEqual(max_area([4, 3, 2, 1, 4],), 16)

    def test_case_4(self) -> None:
        self.assertEqual(max_area([1, 2, 1],), 2)

    def test_case_5(self) -> None:
        self.assertEqual(max_area([0, 5, 0],), 0)

if __name__ == "__main__":
    unittest.main()
