"""Permutation in String — rolling 26-char match counter."""


def check_inclusion(s1: str, s2: str) -> bool:
    """Return True if s2 contains any permutation of lowercase string s1.

    Time: O(|s2|), Space: O(1)
    """
    n1, n2 = len(s1), len(s2)
    if n1 > n2:
        return False
    c1 = [0] * 26
    c2 = [0] * 26
    for i in range(n1):
        c1[ord(s1[i]) - 97] += 1
        c2[ord(s2[i]) - 97] += 1
    matches = sum(1 for i in range(26) if c1[i] == c2[i])
    left = 0
    for right in range(n1, n2):
        if matches == 26:
            return True
        idx = ord(s2[right]) - 97
        c2[idx] += 1
        if c2[idx] == c1[idx]:
            matches += 1
        elif c2[idx] == c1[idx] + 1:
            matches -= 1
        idx_l = ord(s2[left]) - 97
        c2[idx_l] -= 1
        if c2[idx_l] == c1[idx_l]:
            matches += 1
        elif c2[idx_l] == c1[idx_l] - 1:
            matches -= 1
        left += 1
    return matches == 26
