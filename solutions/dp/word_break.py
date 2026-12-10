"""Word Break — bounded-length bottom-up DP."""


def word_break(s: str, word_dict: list[str]) -> bool:
    """Return True if s can be segmented into dictionary words.

    Time: O(n * max_word_len), Space: O(n + |dict|)
    """
    if not s:
        return True
    words = set(word_dict)
    if not words:
        return False
    max_len = max(len(w) for w in words)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True
    for i in range(1, n + 1):
        for j in range(max(0, i - max_len), i):
            if dp[j] and s[j:i] in words:
                dp[i] = True
                break
    return dp[n]
