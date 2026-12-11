"""Container With Most Water — greedy two-pointer narrowing."""


def max_area(height: list[int]) -> int:
    """Compute maximum water container area formed by two vertical lines.

    Time: O(n), Space: O(1)
    """
    lo, hi = 0, len(height) - 1
    best = 0
    while lo < hi:
        h_lo, h_hi = height[lo], height[hi]
        width = hi - lo
        if h_lo < h_hi:
            best = max(best, h_lo * width)
            lo += 1
        else:
            best = max(best, h_hi * width)
            hi -= 1
    return best
