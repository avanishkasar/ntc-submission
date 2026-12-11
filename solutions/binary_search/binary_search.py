"""Binary Search — standard inclusive bounds implementation."""


def binary_search(nums: list[int], target: int) -> int:
    """Return index of target in sorted nums or -1 if absent.

    Time: O(log n), Space: O(1)
    """
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
