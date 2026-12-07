"""Reverse Bits — 32-bit bitwise shift accumulator."""


def reverse_bits(n: int) -> int:
    """Reverse bits of a 32-bit unsigned integer.

    Time: O(1), Space: O(1)
    """
    res = 0
    for _ in range(32):
        res = (res << 1) | (n & 1)
        n >>= 1
    return res
