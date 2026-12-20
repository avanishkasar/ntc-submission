"""Unit tests for Word Search."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.backtracking.word_search import exist


class TestWordSearch(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(exist([['A','B','C','E'],['S','F','C','S'],['A','D','E','E']], 'ABCCED'), True)

    def test_case_2(self) -> None:
        self.assertEqual(exist([['A','B','C','E'],['S','F','C','S'],['A','D','E','E']], 'SEE'), True)

    def test_case_3(self) -> None:
        self.assertEqual(exist([['A','B','C','E'],['S','F','C','S'],['A','D','E','E']], 'ABCB'), False)

    def test_case_4(self) -> None:
        self.assertEqual(exist([['a']], 'a'), True)

    def test_case_5(self) -> None:
        self.assertEqual(exist([['a']], 'b'), False)

if __name__ == "__main__":
    unittest.main()
