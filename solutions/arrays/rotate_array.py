"""Rotate Array — in-place triple reversal."""


def _reverse(arr: list[int], left: int, right: int) -> None:
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1


def rotate_array(nums: list[int], k: int) -> list[int]:
    """Rotate nums to the right by k steps in-place.

    Time: O(n), Space: O(1)
    """
    n = len(nums)
    if n == 0:
        return nums
    k %= n
    if k == 0:
        return nums
    _reverse(nums, 0, n - 1)
    _reverse(nums, 0, k - 1)
    _reverse(nums, k, n - 1)
    return nums
