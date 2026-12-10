"""Word Search — grid backtracking with visited sentinel marking."""


def exist(board: list[list[str]], word: str) -> bool:
    """Check if word can be formed from horizontally/vertically adjacent cells.

    Time: O(m * n * 3^L), Space: O(L)
    """
    if not word:
        return True
    if not board or not board[0]:
        return False
    rows, cols = len(board), len(board[0])
    grid = [row[:] for row in board]

    def dfs(r: int, c: int, idx: int) -> bool:
        if idx == len(word):
            return True
        if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != word[idx]:
            return False
        ch = grid[r][c]
        grid[r][c] = "#"
        found = (
            dfs(r + 1, c, idx + 1)
            or dfs(r - 1, c, idx + 1)
            or dfs(r, c + 1, idx + 1)
            or dfs(r, c - 1, idx + 1)
        )
        grid[r][c] = ch
        return found

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == word[0] and dfs(r, c, 0):
                return True
    return False
