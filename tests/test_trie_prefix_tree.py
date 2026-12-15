"""Unit tests for Implement Trie (Prefix Tree)."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.trees.trie_prefix_tree import run_trie_ops


class TestTriePrefixTree(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(run_trie_ops([('insert', 'apple'), ('search', 'apple'), ('search', 'app'), ('starts_with', 'app'), ('insert', 'app'), ('search', 'app')],), [None, True, False, True, None, True])

    def test_case_2(self) -> None:
        self.assertEqual(run_trie_ops([('search', 'empty')],), [False])

    def test_case_3(self) -> None:
        self.assertEqual(run_trie_ops([('insert', ''), ('search', ''), ('starts_with', '')],), [None, True, True])

    def test_case_4(self) -> None:
        self.assertEqual(run_trie_ops([('insert', 'cat'), ('insert', 'car'), ('starts_with', 'ca'), ('search', 'cap')],), [None, None, True, False])

if __name__ == "__main__":
    unittest.main()
