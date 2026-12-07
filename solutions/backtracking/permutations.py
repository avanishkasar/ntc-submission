"""Permutations — in-place swap backtracking."""


def permute(nums: list[int]) -> list[list[int]]:
    """Generate all distinct orderings of unique integers in nums.

    Time: O(n * n!), Space: O(n) stack
    """
    arr = nums[:]
    res: list[list[int]] = []

    def backtrack(idx: int) -> None:
        if idx == len(arr):
            res.append(arr[:])
            return
        for i in range(idx, len(arr)):
            arr[idx], arr[i] = arr[i], arr[idx]
            backtrack(idx + 1)
            arr[idx], arr[i] = arr[i], arr[idx]

    backtrack(0)
    return res


def permute_sorted(nums: list[int]) -> list[list[int]]:
    """Return lexicographically sorted permutations."""
    return sorted(permute(nums))
