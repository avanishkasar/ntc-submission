"""Pow(x, n) — iterative binary exponentiation."""


def my_pow(x: float, n: int) -> float:
    """Compute x raised to integer power n using squaring.

    Time: O(log |n|), Space: O(1)
    """
    if n == 0:
        return 1.0
    if n < 0:
        x = 1.0 / x
        n = -n
    res = 1.0
    base = x
    while n > 0:
        if n & 1:
            res *= base
        base *= base
        n >>= 1
    return round(res, 9)
