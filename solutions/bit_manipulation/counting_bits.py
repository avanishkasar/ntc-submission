"""Counting Bits — bit-shift DP recurrence."""


def count_bits(n: int) -> list[int]:
    """Return popcount for every integer from 0 to n inclusive.

    Time: O(n), Space: O(n)
    """
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i >> 1] + (i & 1)
    return dp
