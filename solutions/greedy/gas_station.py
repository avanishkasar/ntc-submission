"""Gas Station — single-pass Kadane-style circular reset."""


def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    """Find starting gas station index to complete circular route, or -1.

    Time: O(n), Space: O(1)
    """
    total = 0
    tank = 0
    start = 0
    for i, (g, c) in enumerate(zip(gas, cost)):
        diff = g - c
        total += diff
        tank += diff
        if tank < 0:
            tank = 0
            start = i + 1
    return start if total >= 0 else -1
