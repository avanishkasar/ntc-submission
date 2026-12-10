"""3Sum — sorting with duplicate-skipping two pointers."""


def three_sum(nums: list[int]) -> list[list[int]]:
    """Find all unique triplets in nums summing to zero.

    Time: O(n^2), Space: O(1) extra (excluding output)
    """
    nums.sort()
    res: list[list[int]] = []
    n = len(nums)
    for i, a in enumerate(nums):
        if a > 0:
            break
        if i > 0 and a == nums[i - 1]:
            continue
        lo, hi = i + 1, n - 1
        while lo < hi:
            s = a + nums[lo] + nums[hi]
            if s < 0:
                lo += 1
            elif s > 0:
                hi -= 1
            else:
                res.append([a, nums[lo], nums[hi]])
                lo += 1
                hi -= 1
                while lo < hi and nums[lo] == nums[lo - 1]:
                    lo += 1
    return res
