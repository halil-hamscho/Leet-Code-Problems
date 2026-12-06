from typing import List
"""

DFS with FLOOD FIILL
- permanently mark cells as visited and never restore them

State
    (row, col) identifies the cell being explored
    Each time the outer loop finds an unvisited 1, we discovered a new island

Decisions
    up down left right
    - out of bounds

Base Cases
    - 

Time: O(R x C)
    - outer loop inspects every cell, and DFS calls combined visit each land cell once

Space: O(R x C)

"""
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])

        def dfs(row, col, grid):
            # needs AND since we need both coordinates inside their bounds
            if not (0 <= row < ROWS and 0 <= col < COLS):
                return 

            if grid[row][col] != "1":
                return

            grid[row][col] = "#"

            # Up, Down, Left, Right
            dfs(row - 1, col, grid)
            dfs(row + 1, col, grid)
            dfs(row, col - 1, grid)
            dfs(row, col + 1, grid)

            return

        result = 0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    dfs(r, c, grid)
                    result += 1

        return result

if __name__ == "__main__":
    grid = [
    ["1","1","0","0","0"],
    ["1","1","0","0","0"],
    ["0","0","1","0","0"],
    ["0","0","0","1","1"]
    ]
    result = Solution().numIslands(grid)