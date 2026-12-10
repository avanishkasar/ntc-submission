"""Encode and Decode Strings — length-prefixed framing protocol."""


def encode(strs: list[str]) -> str:
    """Serialize list of arbitrary strings into a single length-delimited string.

    Time: O(N), Space: O(N)
    """
    return "".join(f"{len(s)}#{s}" for s in strs)


def decode(s: str) -> list[str]:
    """Deserialize length-delimited string back into original list."""
    res: list[str] = []
    i = 0
    while i < len(s):
        j = s.find("#", i)
        if j == -1:
            raise ValueError("Malformed length prefix")
        length = int(s[i:j])
        start = j + 1
        res.append(s[start : start + length])
        i = start + length
    return res


def roundtrip(strs: list[str]) -> list[str]:
    """Helper verifying encode/decode invertibility."""
    return decode(encode(strs))
