"""Unit tests for Gas Station."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.greedy.gas_station import can_complete_circuit


class TestGasStation(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]), 3)

    def test_case_2(self) -> None:
        self.assertEqual(can_complete_circuit([2, 3, 4], [3, 4, 3]), -1)

    def test_case_3(self) -> None:
        self.assertEqual(can_complete_circuit([5, 1, 2, 3, 4], [4, 4, 1, 5, 1]), 4)

    def test_case_4(self) -> None:
        self.assertEqual(can_complete_circuit([4], [4]), 0)

    def test_case_5(self) -> None:
        self.assertEqual(can_complete_circuit([3], [4]), -1)

if __name__ == "__main__":
    unittest.main()
