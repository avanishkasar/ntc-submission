"""Car Fleet — reverse-sorted arrival time monotonic stack."""


def car_fleet(target: int, position: list[int], speed: list[int]) -> int:
    """Count distinct car fleets arriving at destination target.

    Time: O(n log n), Space: O(n)
    """
    fleets = 0
    slowest_eta = 0.0
    for pos, spd in sorted(zip(position, speed), reverse=True):
        eta = (target - pos) / spd
        if eta > slowest_eta:
            fleets += 1
            slowest_eta = eta
    return fleets
