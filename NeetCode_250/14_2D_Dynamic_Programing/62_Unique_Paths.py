from functools import cache

"""
State: dp[r][c]

Decisions: (one down or one right)
    - move row + 1
    - move col + 1

Base Cases:
    - r == row (out of bounds) return 0
    - c == col (out of bounds) return 0

    - r == row - 1 and c == col - 1 (finish) return 1

Recurrence:
    dfs(row + 1, col) + dfs(row, col + 1)

"""

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # Brute Force Solution O(2^(m + n))
        # Every state branches into 2 decisions
        r = m
        c = n
        def dfs(row, col):
            if row == r or c == col:
                return 0
            if row == r - 1 and col == c - 1:
                return 1

            return (dfs(row + 1, col) + 
                    dfs(row, col + 1))

        return dfs(0, 0)


    def uniquePaths(self, m: int, n: int) -> int:
    # Memoization
        """
        each state (row, col) returns the number of unique paths
        from that position to the destination
        unique (row, col) combinations
        m x n unique valid states
        work per state: O(2) (2 decisions)
        Time = unique states x work per state
        Time: O(m x n)
        Recursion Stack: O(m + n) since for a 3x7 grid
        move down 2 times, move right 6 times
        """
        r = m
        c = n
        @cache
        def dfs(row, col):
            if row == r or c == col:
                return 0
            if row == r - 1 and col == c - 1:
                return 1

            return (dfs(row + 1, col) + 
                    dfs(row, col + 1))

        return dfs(0, 0)

    def uniquePaths2(self, m: int, n: int) -> int:
    # Tabulation
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        dp[m - 1][n - 1] = 1

        for row in range(m - 1, -1, -1):
            for col in range(n - 1, -1, -1):
                if row == m - 1 and col == n - 1:
                    continue

                dp[row][col] = dp[row + 1][col] + dp[row][col + 1]

        return dp[0][0]


    def uniquePaths2(self, m: int, n: int) -> int:
    # Tabulation (Optimized Space)
        """
        every bottom is then turned to current so O(mn) turns to O(2n) -> O(n)
        """
        
        bottom = [0] * (n + 1)
        current = [0] * (n + 1)
        current[n] = 1

        for _ in range(m - 1, -1, -1):
            for col in range(n - 1, -1, -1):
                current[col] = bottom[col] + current[col + 1]

            bottom = current
            current = [0] * (n + 1)

        return current[0]

    """
    there is another optimization

    the bottom most row is all 1's because there is only one way to 
    reach the destination
    Space: O(n)
    """
    def uniquePaths3(self, m: int, n: int) -> int:
        dp = [1] * n

        for _ in range(m - 2, -1, -1):
            for col in range(n - 2, -1, -1):
                dp[col] += dp[col + 1]

        return dp[0]

if __name__ == "__main__":
    result = Solution().uniquePaths3(3, 7)

