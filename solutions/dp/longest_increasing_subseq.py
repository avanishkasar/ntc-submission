"""Longest Increasing Subsequence — patience sorting tails with bisect_left."""
from bisect import bisect_left


def length_of_lis(nums: list[int]) -> int:
    """Find length of longest strictly increasing subsequence.

    Time: O(n log n), Space: O(n)
    """
    tails: list[int] = []
    for val in nums:
        pos = bisect_left(tails, val)
        if pos == len(tails):
            tails.append(val)
        else:
            tails[pos] = val
    return len(tails)
