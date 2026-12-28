"""
Given a m x n grid filled with non-negative numbers, 
find a path from top left to bottom right, which minimizes the sum of all numbers along its path.

Note: You can only move either down or right at any point in time.

Decisions:
    - move down
    - move right

State:
    dp[row][col]: current min sum path

Recurrence:

    dp[row][col] = min(current, dp[row + 1][col], dp[row][col + 1])

since we want to minimize, we should probably initialize with float("inf")
"""
from functools import cache

class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        """
        dfs(row, col) repesents the minimum path sum from current cell to destination

        recurrence:
        grid[row][col] + min(down, right)

        Unique States: O(r x c)
        Work per State: O(2)
        Time: O(r x c)

        Recursive Stack: O(r + c)
        Cache: O(r x c)
        Space: O(r x c)
        """
        # Top Down Approach
        ROWS = len(grid)
        COLS = len(grid[0])

        @cache 
        def dfs(row, col):

            if row == ROWS or col == COLS:
                return float("inf")

            if row == ROWS - 1 and col == COLS - 1:
                return grid[row][col]

            current = min(dfs(row + 1, col), dfs(row, col + 1))

            return grid[row][col] + current 

        result = dfs(0, 0)
        return result

    def minPathSumBottomUp(self, grid: list[list[int]]) -> int:

        """
        Bottom Up Tabulation

        dp table initialized with float("inf") since we are minimizing

        recurrence:
        grid[row][col] + min(dp[row + 1][col], dp[row][col + 1])

        Time: O(R x C)
        Space: O(R x C)
        - replaced the recursive stack and cache with a dp
        
        """

        ROWS = len(grid)
        COLS = len(grid[0])

        dp = [[float("inf")] * (COLS + 1) for _ in range(ROWS + 1)]
        dp[ROWS - 1][COLS - 1] = grid[ROWS - 1][COLS - 1]

        for row in range(ROWS - 1, -1, -1):
            for col in range(COLS - 1, -1, -1):
                if row == ROWS - 1 and col == COLS - 1:
                    continue

                dp[row][col] = grid[row][col] + min(dp[row + 1][col], dp[row][col + 1])

        return dp[0][0]

    def minPathSumBottomUpOptimized(self, grid: list[list[int]]) -> int:
        """
        Space Optimized
        O(ROWS x COLS) turn to O(2COLS) -> O(COLS)

        recurrence:
        cost + min(down, right)
        """
        ROWS = len(grid)
        COLS = len(grid[0])

        bottom = [float("inf")] * (COLS + 1)
        current = [0] * (COLS + 1)

        for row in range(ROWS - 1, -1, -1):
            for col in range(COLS - 1, -1, -1):
                current[col] = grid[row][col] + min(bottom[col], current[col + 1])

            bottom = current
            current = [float("inf")] * (COLS + 1)

        return bottom[0]


if __name__ == "__main__":
    grid = [[1,3,1],[1,5,1],[4,2,1]]
    result = Solution().minPathSumBottomUpOptimized(grid)
        