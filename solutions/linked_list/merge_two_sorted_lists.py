"""Merge Two Sorted Lists — sentinel node iterative splice."""


class ListNode:
    def __init__(self, val: int = 0, nxt: "ListNode | None" = None):
        self.val = val
        self.next = nxt


def merge_two_lists(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
    """Merge two ascending singly linked lists into one sorted list.

    Time: O(m + n), Space: O(1)
    """
    dummy = tail = ListNode()
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next, l1 = l1, l1.next
        else:
            tail.next, l2 = l2, l2.next
        tail = tail.next
    tail.next = l1 if l1 is not None else l2
    return dummy.next


def merge_lists_from_py(a: list[int], b: list[int]) -> list[int]:
    """Helper wrapper converting Python lists to/from ListNode."""
    def build(vals: list[int]) -> ListNode | None:
        dummy = tail = ListNode()
        for v in vals:
            tail.next = ListNode(v)
            tail = tail.next
        return dummy.next

    out: list[int] = []
    cur = merge_two_lists(build(a), build(b))
    while cur:
        out.append(cur.val)
        cur = cur.next
    return out
