"""Contains Duplicate — hash set membership check."""


def contains_duplicate(nums: list[int]) -> bool:
    """Return True if any integer appears at least twice in nums.

    Time: O(n), Space: O(n)
    """
    seen: set[int] = set()
    for val in nums:
        if val in seen:
            return True
        seen.add(val)
    return False
