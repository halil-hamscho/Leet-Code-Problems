"""
Classic DP Problem

"""
from functools import cache

class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        @cache
        def dfs(i, j):
            # Out of Bounds
            if i == len(text1) or j == len(text2):
                return 0

            # Match
            if text1[i] == text2[j]:
                return 1 + dfs(i + 1, j + 1)

            # No Match
            return max(dfs(i + 1, j), dfs(i, j + 1))

        return dfs(0, 0)

    def longestCommonSubsequenceBottomUp(self, text1: str, text2: str) -> int:
        """
        dp[i][j] = LCS so far at i, j

        We depend on 3 things
        Up, Left and Diagonal
        Time: O(R x C)
        Space: O(R x C)
        """
        COLS = len(text1) # columns
        ROWS = len(text2) # rows

        dp = [[0] * (COLS + 1) for _ in range(ROWS + 1)]

        for row in range(1, ROWS + 1):
            for col in range(1, COLS + 1):

                # Match
                if text1[col - 1] == text2[row - 1]:
                    # take the diagonal since that is the previous LCS before adding these two matching characters
                    dp[row][col] = 1 + dp[row - 1][col - 1]

                # No Match (Up, Left)
                else:
                    dp[row][col] = max(dp[row - 1][col], dp[row][col - 1])

        return dp[ROWS][COLS]

    def longestCommonSubsequenceBottomUpOptimized(self, text1: str, text2: str) -> int:
        """
        Time: O(R x C)
        Space: O(min(R, C))
        Depend on Only Up, Left and Diagonal

        State:
            dp[i][j] represents the LCS length of 
                text1[:i] and text2[:j]

        Recurrence:
            - Match -> Extend the previous diagonal by 1
            - Mismatch -> Take the maximum of up and left, representing
                skipping either character

        Note: 
            Biggest Takeaway:
                Solve the dependencies before solving the current state

            For LCS, the diagnonal represents the optimal answer before including
            both matching characters. Since that subproblem is already solved, we simply extend it
            by 1. 
        """
        if len(text1) < len(text2):
            text1, text2 = text2, text1

        ROWS = len(text1)
        COLS = len(text2)

        current = [0] * (COLS + 1)
        previous = [0] * (COLS + 1)

        for row in range(1, ROWS + 1):
            for col in range(1, COLS + 1):

                # Match:
                if text1[row - 1] == text2[col - 1]:
                    # Diagonal
                    current[col] = 1 + previous[col - 1]

                else:
                    # No Match
                    current[col] = max(current[col - 1], previous[col])

            previous = current
            current = [0] * (COLS + 1)

        return previous[-1]

if __name__ == "__main__":
    text1 = "abcde"
    text2 = "ace"
    result = Solution().longestCommonSubsequenceBottomUpOptimized(text1, text2)