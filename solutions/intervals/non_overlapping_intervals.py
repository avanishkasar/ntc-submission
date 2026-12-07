"""Non-overlapping Intervals — greedy earliest-end selection."""


def erase_overlap_intervals(intervals: list[list[int]]) -> int:
    """Return minimum intervals to remove so remaining intervals never overlap.

    Time: O(n log n), Space: O(n) sort
    """
    if not intervals:
        return 0
    ordered = sorted(intervals, key=lambda x: x[1])
    removed = 0
    prev_end = ordered[0][1]
    for start, end in ordered[1:]:
        if start < prev_end:
            removed += 1
        else:
            prev_end = end
    return removed
