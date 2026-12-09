"""Unique Paths — space-compressed 1D grid DP."""


def unique_paths(m: int, n: int) -> int:
    """Count top-left to bottom-right grid paths moving only right or down.

    Time: O(m * n), Space: O(min(m, n))
    """
    if m <= 0 or n <= 0:
        return 0
    if m < n:
        m, n = n, m
    row = [1] * n
    for _ in range(1, m):
        for c in range(1, n):
            row[c] += row[c - 1]
    return row[-1]
