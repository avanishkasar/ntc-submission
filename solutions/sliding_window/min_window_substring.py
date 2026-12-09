"""Minimum Window Substring — two-pointer frequency matching."""
from collections import Counter


def min_window(s: str, t: str) -> str:
    """Return smallest substring of s containing all characters of t.

    Time: O(|s| + |t|), Space: O(|t|)
    """
    if not t or len(s) < len(t):
        return ""
    need = Counter(t)
    window: dict[str, int] = {}
    have, required = 0, len(need)
    best = (0, 0)
    best_len = len(s) + 1
    left = 0
    for right, ch in enumerate(s):
        window[ch] = window.get(ch, 0) + 1
        if ch in need and window[ch] == need[ch]:
            have += 1
        while have == required:
            cur_len = right - left + 1
            if cur_len < best_len:
                best = (left, right + 1)
                best_len = cur_len
            l_ch = s[left]
            window[l_ch] -= 1
            if l_ch in need and window[l_ch] < need[l_ch]:
                have -= 1
            left += 1
    return s[best[0] : best[1]] if best_len <= len(s) else ""
