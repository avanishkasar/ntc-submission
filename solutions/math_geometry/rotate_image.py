"""Rotate Image — transpose plus horizontal row reflection."""


def rotate_image(matrix: list[list[int]]) -> list[list[int]]:
    """Rotate n x n matrix 90 degrees clockwise in-place.

    Time: O(n^2), Space: O(1)
    """
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    for row in matrix:
        row.reverse()
    return matrix
