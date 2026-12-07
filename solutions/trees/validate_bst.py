"""Validate Binary Search Tree — range-bounded recursive DFS."""
import math


class TreeNode:
    def __init__(self, val: int = 0, left: "TreeNode | None" = None, right: "TreeNode | None" = None):
        self.val = val
        self.left = left
        self.right = right


def is_valid_bst(root: TreeNode | None) -> bool:
    """Verify strict binary search tree ordering property across all nodes.

    Time: O(n), Space: O(h)
    """
    def check(node: TreeNode | None, lo: float, hi: float) -> bool:
        if not node:
            return True
        if not (lo < node.val < hi):
            return False
        return check(node.left, lo, node.val) and check(node.right, node.val, hi)

    return check(root, -math.inf, math.inf)


def is_valid_bst_list(vals: list[int | None]) -> bool:
    """Build tree from level-order array and check BST validity."""
    if not vals:
        return True
    nodes = [TreeNode(v) if v is not None else None for v in vals]
    for i, node in enumerate(nodes):
        if node:
            li, ri = 2 * i + 1, 2 * i + 2
            if li < len(nodes):
                node.left = nodes[li]
            if ri < len(nodes):
                node.right = nodes[ri]
    return is_valid_bst(nodes[0])
