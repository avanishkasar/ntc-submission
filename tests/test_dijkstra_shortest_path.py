"""Unit tests for Network Delay Time (Dijkstra)."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.graphs.dijkstra_shortest_path import network_delay_time


class TestDijkstraShortestPath(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(network_delay_time([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), 2)

    def test_case_2(self) -> None:
        self.assertEqual(network_delay_time([[1, 2, 1]], 2, 1), 1)

    def test_case_3(self) -> None:
        self.assertEqual(network_delay_time([[1, 2, 1]], 2, 2), -1)

    def test_case_4(self) -> None:
        self.assertEqual(network_delay_time([], 1, 1), 0)

    def test_case_5(self) -> None:
        self.assertEqual(network_delay_time([[1, 2, 5], [1, 3, 1], [3, 2, 2]], 3, 1), 3)

if __name__ == "__main__":
    unittest.main()
