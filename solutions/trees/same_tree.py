"""Same Tree — structural and value equality DFS."""


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode | None" = None, right: "TreeNode | None" = None):
        self.val = val
        self.left = left
        self.right = right


def is_same_tree(p: TreeNode | None, q: TreeNode | None) -> bool:
    """Return True if two binary trees have identical structure and node values.

    Time: O(n), Space: O(h)
    """
    if p is None and q is None:
        return True
    if p is None or q is None or p.val != q.val:
        return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


def is_same_tree_list(a: list[int | None], b: list[int | None]) -> bool:
    """Build two level-order trees and check equality."""
    def build(vals: list[int | None]) -> TreeNode | None:
        if not vals:
            return None
        nodes = [TreeNode(v) if v is not None else None for v in vals]
        for i, n in enumerate(nodes):
            if n:
                if 2 * i + 1 < len(nodes):
                    n.left = nodes[2 * i + 1]
                if 2 * i + 2 < len(nodes):
                    n.right = nodes[2 * i + 2]
        return nodes[0]

    return is_same_tree(build(a), build(b))
