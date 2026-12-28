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

    def uniquePathsWithObstaclesBottomUp(self, obstacleGrid: list[list[int]]) -> int:
        """
        Bottom Up tabulation
        an obstacle contributes 0 valid paths
        dp[row][col] represents the # of valid paths from that cell to the destination
        Time: O(rows x cols)
        Space: O((rows + 1) x (cols + 1))
        
        """
        ROWS = len(obstacleGrid)
        COLS = len(obstacleGrid[0])

        dp = [[0] * (COLS + 1) for _ in range(ROWS + 1)]

        dp[ROWS - 1][COLS - 1] = 1

        for row in range(ROWS - 1, -1, - 1):
            for col in range(COLS - 1, -1, -1):

                if row == ROWS - 1 and col == COLS - 1:
                    continue 

                if obstacleGrid[row][col] == 1:
                    continue

                dp[row][col] = dp[row + 1][col] + dp[row][col + 1]

        return dp[0][0]

if __name__ == "__main__":
    obstacleGrid = [[0,0,0],[0,1,0],[0,0,0]]
    result = Solution().uniquePathsWithObstaclesBottomUp(obstacleGrid)
        