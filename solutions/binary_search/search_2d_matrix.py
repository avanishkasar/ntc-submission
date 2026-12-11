"""Search a 2D Matrix — virtual flattened sorted array binary search."""


def search_matrix(matrix: list[list[int]], target: int) -> bool:
    """Search for target in row-wise and column-wise strictly ordered matrix.

    Time: O(log(m * n)), Space: O(1)
    """
    if not matrix or not matrix[0]:
        return False
    rows, cols = len(matrix), len(matrix[0])
    lo, hi = 0, rows * cols - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        val = matrix[mid // cols][mid % cols]
        if val == target:
            return True
        if val < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False
