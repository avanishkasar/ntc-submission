"""Single Number — bitwise XOR cancellation."""


def single_number(nums: list[int]) -> int:
    """Find the element appearing once when all others appear twice.

    Time: O(n), Space: O(1)
    """
    acc = 0
    for val in nums:
        acc ^= val
    return acc
