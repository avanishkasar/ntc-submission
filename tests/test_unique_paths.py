"""Unit tests for Unique Paths."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.dp.unique_paths import unique_paths


class TestUniquePaths(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(unique_paths(3, 7), 28)

    def test_case_2(self) -> None:
        self.assertEqual(unique_paths(3, 2), 3)

    def test_case_3(self) -> None:
        self.assertEqual(unique_paths(1, 1), 1)

    def test_case_4(self) -> None:
        self.assertEqual(unique_paths(1, 5), 1)

    def test_case_5(self) -> None:
        self.assertEqual(unique_paths(7, 3), 28)

if __name__ == "__main__":
    unittest.main()
