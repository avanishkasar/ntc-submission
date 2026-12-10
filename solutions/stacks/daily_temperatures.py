"""Daily Temperatures — monotonic decreasing index stack."""


def daily_temperatures(temperatures: list[int]) -> list[int]:
    """Compute days to wait for a warmer temperature for each day.

    Time: O(n), Space: O(n)
    """
    ans = [0] * len(temperatures)
    stack: list[int] = []
    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            prev = stack.pop()
            ans[prev] = i - prev
        stack.append(i)
    return ans
