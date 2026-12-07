"""Combination Sum — sorted pruning DFS with unlimited reuse."""


def combination_sum(candidates: list[int], target: int) -> list[list[int]]:
    """Return all unique combinations of candidates summing to target.

    Time: O(N^(T/M)), Space: O(T/M) recursion depth
    """
    ordered = sorted(candidates)
    res: list[list[int]] = []

    def dfs(start: int, cur: list[int], rem: int) -> None:
        if rem == 0:
            res.append(cur[:])
            return
        for i in range(start, len(ordered)):
            val = ordered[i]
            if val > rem:
                break
            cur.append(val)
            dfs(i, cur, rem - val)
            cur.pop()

    dfs(0, [], target)
    return res
