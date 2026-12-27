"""
Robot starts at the top left, destination is bottom right
Can only move down or right

obstacle is 1
space is 0


Decisions:
    - down
    - right

Base Cases:
    - out of bounds: return 0
    - destination: return 1
    - obstacle: return 0

Recurrence:
    dfs(row + 1, col)
    dfs(row, col + 1)
"""
from functools import cache
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        """
        Pattern: Top Down 2D DP memoization
        Time: O(rows x cols) 
        Space: O(rows x cols) + O(rows + cols)
            - cache can hold rows x cols unique states
            - worst recursive stack is row + col 
        """

        ROWS = len(obstacleGrid)
        COLS = len(obstacleGrid[0])
        @cache
        def dfs(row, col):

            if row == ROWS or col == COLS:
                return 0

            if obstacleGrid[row][col] == 1:
                return 0

            if row == ROWS - 1 and col == COLS - 1:
                return 1

            return dfs(row + 1, col) + dfs(row, col + 1)

        return dfs(0, 0)


if __name__ == "__main__":
    obstacleGrid = [[0,0,0],[0,1,0],[0,0,0]]
    result = Solution().uniquePathsWithObstacles(obstacleGrid)
        