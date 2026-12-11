"""Insert Interval — linear three-phase merge."""


def insert_interval(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:
    """Insert new_interval into sorted non-overlapping intervals and merge.

    Time: O(n), Space: O(n)
    """
    res: list[list[int]] = []
    ns, ne = new_interval
    for i, (s, e) in enumerate(intervals):
        if ne < s:
            res.append([ns, ne])
            res.extend(intervals[i:])
            return res
        if ns > e:
            res.append([s, e])
        else:
            ns = min(ns, s)
            ne = max(ne, e)
    res.append([ns, ne])
    return res
