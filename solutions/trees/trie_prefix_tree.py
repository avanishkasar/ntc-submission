"""Implement Trie (Prefix Tree) — dictionary-backed prefix nodes."""


class TrieNode:
    __slots__ = ("children", "end")

    def __init__(self) -> None:
        self.children: dict[str, "TrieNode"] = {}
        self.end = False


class Trie:
    """Prefix tree supporting insert, exact word search, and prefix queries."""

    def __init__(self) -> None:
        self.root = TrieNode()

    def _walk(self, text: str) -> TrieNode | None:
        cur = self.root
        for ch in text:
            cur = cur.children.get(ch)
            if cur is None:
                return None
        return cur

    def insert(self, word: str) -> None:
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.end = True

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return bool(node and node.end)

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None


def run_trie_ops(ops: list[tuple[str, str]]) -> list[bool | None]:
    """Execute scripted trie commands and collect outputs."""
    t = Trie()
    out: list[bool | None] = []
    for op, arg in ops:
        if op == "insert":
            t.insert(arg)
            out.append(None)
        elif op == "search":
            out.append(t.search(arg))
        elif op == "starts_with":
            out.append(t.starts_with(arg))
    return out
