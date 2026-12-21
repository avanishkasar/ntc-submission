"""Unit tests for Last Stone Weight."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.heap.last_stone_weight import last_stone_weight


class TestLastStoneWeight(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(last_stone_weight([2, 7, 4, 1, 8, 1],), 1)

    def test_case_2(self) -> None:
        self.assertEqual(last_stone_weight([1],), 1)

    def test_case_3(self) -> None:
        self.assertEqual(last_stone_weight([5, 5],), 0)

    def test_case_4(self) -> None:
        self.assertEqual(last_stone_weight([],), 0)

    def test_case_5(self) -> None:
        self.assertEqual(last_stone_weight([10, 4, 2, 10],), 2)

if __name__ == "__main__":
    unittest.main()
