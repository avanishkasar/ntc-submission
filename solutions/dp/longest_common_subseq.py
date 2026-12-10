"""Longest Common Subsequence — rolling-row O(min(m, n)) DP."""


def longest_common_subsequence(text1: str, text2: str) -> int:
    """Find length of longest common subsequence between two strings.

    Time: O(m * n), Space: O(min(m, n))
    """
    if len(text1) < len(text2):
        text1, text2 = text2, text1
    n = len(text2)
    prev = [0] * (n + 1)
    for c1 in text1:
        curr = [0] * (n + 1)
        for j, c2 in enumerate(text2):
            if c1 == c2:
                curr[j + 1] = prev[j] + 1
            else:
                curr[j + 1] = max(prev[j + 1], curr[j])
        prev = curr
    return prev[n]
