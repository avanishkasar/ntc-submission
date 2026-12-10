"""Last Stone Weight — negated max-heap simulation."""
import heapq


def last_stone_weight(stones: list[int]) -> int:
    """Simulate smashing heaviest stones until at most one remains.

    Time: O(n log n), Space: O(n)
    """
    heap = [-s for s in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        first = -heapq.heappop(heap)
        second = -heapq.heappop(heap)
        if first != second:
            heapq.heappush(heap, -(first - second))
    return -heap[0] if heap else 0
