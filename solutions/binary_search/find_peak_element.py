"""Find Peak Element — binary search descending slope check."""


def find_peak_element(nums: list[int]) -> int:
    """Return index of any local peak element in nums.

    Time: O(log n), Space: O(1)
    """
    if not nums:
        return -1
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] > nums[mid + 1]:
            hi = mid
        else:
            lo = mid + 1
    return lo
