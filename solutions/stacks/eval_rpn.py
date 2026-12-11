"""Evaluate Reverse Polish Notation — stack-based arithmetic with zero truncation."""


def eval_rpn(tokens: list[str]) -> int:
    """Evaluate arithmetic expression in Reverse Polish Notation.

    Time: O(n), Space: O(n)
    """
    stack: list[int] = []
    ops = {
        "+": lambda a, b: a + b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: int(a / b),
    }
    for tok in tokens:
        if tok in ops:
            b, a = stack.pop(), stack.pop()
            stack.append(ops[tok](a, b))
        else:
            stack.append(int(tok))
    return stack[-1] if stack else 0
