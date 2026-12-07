"""K Closest Points to Origin — bounded size-k max-heap."""
import heapq


def k_closest(points: list[list[int]], k: int) -> list[list[int]]:
    """Return k points closest to Euclidean origin (0, 0).

    Time: O(n log k), Space: O(k)
    """
    if k <= 0:
        return []
    heap: list[tuple[int, int, int]] = []
    for x, y in points:
        neg_d2 = -(x * x + y * y)
        if len(heap) < k:
            heapq.heappush(heap, (neg_d2, x, y))
        elif neg_d2 > heap[0][0]:
            heapq.heapreplace(heap, (neg_d2, x, y))
    return [[x, y] for _, x, y in heap]


def k_closest_sorted(points: list[list[int]], k: int) -> list[list[int]]:
    """Deterministic sorted wrapper for test assertions."""
    return sorted(k_closest(points, k))
