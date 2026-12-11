"""Koko Eating Bananas — monotonic feasibility binary search on answer."""


def min_eating_speed(piles: list[int], h: int) -> int:
    """Find minimum integer eating speed k to finish all piles within h hours.

    Time: O(n log max(piles)), Space: O(1)
    """
    if not piles:
        return 0
    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        hours = sum((p + mid - 1) // mid for p in piles)
        if hours <= h:
            hi = mid
        else:
            lo = mid + 1
    return lo
