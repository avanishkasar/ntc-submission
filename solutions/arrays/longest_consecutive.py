"""Longest Consecutive Sequence — hash set sequence-start expansion."""


def longest_consecutive(nums: list[int]) -> int:
    """Return length of longest consecutive elements sequence.

    Time: O(n), Space: O(n)
    """
    if not nums:
        return 0
    num_set = set(nums)
    best = 0
    for n in num_set:
        if n - 1 not in num_set:
            curr = n
            while curr + 1 in num_set:
                curr += 1
            best = max(best, curr - n + 1)
    return best
