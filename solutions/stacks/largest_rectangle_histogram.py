"""Largest Rectangle in Histogram — monotonic increasing stack with sentinel."""


def largest_rectangle_area(heights: list[int]) -> int:
    """Compute area of largest rectangle fitting inside histogram bars.

    Time: O(n), Space: O(n)
    """
    stack: list[int] = []
    best = 0
    for i, h in enumerate(heights + [0]):
        while stack and heights[stack[-1]] > h:
            height = heights[stack.pop()]
            width = i if not stack else i - stack[-1] - 1
            best = max(best, height * width)
        stack.append(i)
    return best
