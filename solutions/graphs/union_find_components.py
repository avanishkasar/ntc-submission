"""Connected Components — Disjoint Set Union with path halving & size rank."""


class UnionFind:
    """Disjoint set supporting O(alpha(n)) find and union."""

    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.size = [1] * n
        self.count = n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self.count -= 1
        return True


def count_components(n: int, edges: list[list[int]]) -> int:
    """Count connected components in an undirected graph of n vertices."""
    uf = UnionFind(n)
    for u, v in edges:
        uf.union(u, v)
    return uf.count
