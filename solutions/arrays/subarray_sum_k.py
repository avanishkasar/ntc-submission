"""Subarray Sum Equals K — prefix sums with frequency map."""
from collections import defaultdict


def subarray_sum(nums: list[int], k: int) -> int:
    """Count continuous subarrays whose sum equals k.

    Time: O(n), Space: O(n)
    """
    counts: dict[int, int] = defaultdict(int)
    counts[0] = 1
    prefix = 0
    total = 0
    for x in nums:
        prefix += x
        if (prefix - k) in counts:
            total += counts[prefix - k]
        counts[prefix] += 1
    return total
