"""Partition Equal Subset Sum — 0/1 knapsack boolean DP."""


def can_partition(nums: list[int]) -> bool:
    """Return True if nums can be partitioned into two equal-sum subsets.

    Time: O(n * target), Space: O(target)
    """
    total = sum(nums)
    if total % 2 != 0:
        return False
    target = total // 2
    dp = [False] * (target + 1)
    dp[0] = True
    for num in nums:
        for s in range(target, num - 1, -1):
            if dp[s - num]:
                dp[s] = True
        if dp[target]:
            return True
    return dp[target]
