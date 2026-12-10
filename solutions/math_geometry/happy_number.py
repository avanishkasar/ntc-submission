"""Happy Number — Floyd cycle detection on digit-square chain."""


def _digit_square_sum(num: int) -> int:
    total = 0
    while num > 0:
        num, d = divmod(num, 10)
        total += d * d
    return total


def is_happy(n: int) -> bool:
    """Return True if repeated sum-of-squares of digits reaches 1.

    Time: O(log n), Space: O(1)
    """
    slow = n
    fast = _digit_square_sum(n)
    while fast != 1 and slow != fast:
        slow = _digit_square_sum(slow)
        fast = _digit_square_sum(_digit_square_sum(fast))
    return fast == 1
