"""Product of Array Except Self — prefix and suffix passes without division."""


def product_except_self(nums: list[int]) -> list[int]:
    """Compute product of all elements except nums[i] for each index i.

    Time: O(n), Space: O(1) auxiliary
    """
    n = len(nums)
    if n == 0:
        return []
    res = [1] * n
    prefix = 1
    for i in range(n):
        res[i] = prefix
        prefix *= nums[i]
    suffix = 1
    for i in range(n - 1, -1, -1):
        res[i] *= suffix
        suffix *= nums[i]
    return res
