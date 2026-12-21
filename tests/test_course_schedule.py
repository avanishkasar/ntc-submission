"""Unit tests for Course Schedule."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.graphs.course_schedule import can_finish


class TestCourseSchedule(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(can_finish(2, [[1, 0]]), True)

    def test_case_2(self) -> None:
        self.assertEqual(can_finish(2, [[1, 0], [0, 1]]), False)

    def test_case_3(self) -> None:
        self.assertEqual(can_finish(4, [[1, 0], [2, 0], [3, 1], [3, 2]]), True)

    def test_case_4(self) -> None:
        self.assertEqual(can_finish(1, []), True)

    def test_case_5(self) -> None:
        self.assertEqual(can_finish(3, [[0, 1], [1, 2], [2, 0]]), False)

if __name__ == "__main__":
    unittest.main()
