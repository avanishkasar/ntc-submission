"""Missing Number — bitwise XOR cancellation avoiding overflow."""


def missing_number(nums: list[int]) -> int:
    """Find the single missing number in [0..n].

    Time: O(n), Space: O(1)
    """
    acc = len(nums)
    for idx, val in enumerate(nums):
        acc ^= idx ^ val
    return acc
