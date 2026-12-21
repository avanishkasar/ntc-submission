"""Unit tests for Evaluate Reverse Polish Notation."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solutions.stacks.eval_rpn import eval_rpn


class TestEvalRpn(unittest.TestCase):
    def test_case_1(self) -> None:
        self.assertEqual(eval_rpn(['2', '1', '+', '3', '*'],), 9)

    def test_case_2(self) -> None:
        self.assertEqual(eval_rpn(['4', '13', '5', '/', '+'],), 6)

    def test_case_3(self) -> None:
        self.assertEqual(eval_rpn(['10', '6', '9', '3', '+', '-11', '*', '/', '*', '17', '+', '5', '+'],), 22)

    def test_case_4(self) -> None:
        self.assertEqual(eval_rpn(['42'],), 42)

    def test_case_5(self) -> None:
        self.assertEqual(eval_rpn(['6', '-3', '/'],), -2)

if __name__ == "__main__":
    unittest.main()
