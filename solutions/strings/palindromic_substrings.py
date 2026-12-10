"""Palindromic Substrings — expand-around-center counting."""


def count_substrings(s: str) -> int:
    """Count all palindromic substrings inside s.

    Time: O(n^2), Space: O(1)
    """
    n = len(s)
    total = 0

    def expand(l: int, r: int) -> int:
        cnt = 0
        while l >= 0 and r < n and s[l] == s[r]:
            cnt += 1
            l -= 1
            r += 1
        return cnt

    for i in range(n):
        total += expand(i, i)
        total += expand(i, i + 1)
    return total
