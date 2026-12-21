"""Unit tests for Merge Two Sorted Lists."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.linked_list.merge_two_sorted_lists import merge_lists_from_py


class TestMergeTwoSortedLists(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(merge_lists_from_py([1, 2, 4], [1, 3, 4]), [1, 1, 2, 3, 4, 4])

    def test_case_2(self) -> None:
        self.assertEqual(merge_lists_from_py([], []), [])

    def test_case_3(self) -> None:
        self.assertEqual(merge_lists_from_py([], [0]), [0])

    def test_case_4(self) -> None:
        self.assertEqual(merge_lists_from_py([5], []), [5])

    def test_case_5(self) -> None:
        self.assertEqual(merge_lists_from_py([1, 5, 9], [2, 3, 8]), [1, 2, 3, 5, 8, 9])

if __name__ == "__main__":
    unittest.main()
