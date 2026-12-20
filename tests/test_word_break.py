"""Unit tests for Word Break."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.dp.word_break import word_break


class TestWordBreak(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(word_break('leetcode', ['leet', 'code']), True)

    def test_case_2(self) -> None:
        self.assertEqual(word_break('applepenapple', ['apple', 'pen']), True)

    def test_case_3(self) -> None:
        self.assertEqual(word_break('catsandog', ['cats', 'dog', 'sand', 'and', 'cat']), False)

    def test_case_4(self) -> None:
        self.assertEqual(word_break('', ['a']), True)

    def test_case_5(self) -> None:
        self.assertEqual(word_break('a', []), False)

if __name__ == "__main__":
    unittest.main()
