"""Move Zeroes — stable in-place slow/fast pointer partitioning."""


def move_zeroes(nums: list[int]) -> list[int]:
    """Shift all zeroes to the end while keeping relative non-zero order.

    Time: O(n), Space: O(1)
    """
    write = 0
    for read, val in enumerate(nums):
        if val != 0:
            if write != read:
                nums[write], nums[read] = nums[read], nums[write]
            write += 1
    return nums
