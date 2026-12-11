"""Longest Repeating Character Replacement — fixed-alphabet sliding window."""


def character_replacement(s: str, k: int) -> int:
    """Find longest substring achievable with at most k replacements.

    Time: O(n), Space: O(1) (at most 26 uppercase keys)
    """
    counts: dict[str, int] = {}
    left = max_freq = best = 0
    for right, ch in enumerate(s):
        counts[ch] = counts.get(ch, 0) + 1
        max_freq = max(max_freq, counts[ch])
        if (right - left + 1) - max_freq > k:
            counts[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best
