"""
Pattern: Bottom up minimum coin change. The squares can be reused, and the picks must add up to 
exactly n

Invariant: Before computing dp[total], every smaller total already has its optimal count
Each candidate adds one pick to the optimal count for the remainder

So in this case
we build up to n by storing the minimum count for each smaller total

to compute dp[total] you try each square that fits, and keep the minimum

Key here is:
candidate = dp[total - root ** 2] + 1

Time: O(n * sqrt(n))
    - we go n iterations
        - every iteration at most sqrt(n) times since that is the max before root ** 2 > total

Space: O(n)
- dp array takes n + 1 spaces
"""

class Solution:
    def numSquaresBottomUp(self, n: int) -> int:
        """
        Unbounded Knapsack
        - Unbounded: each perfect square can be used any number of times (1, 4, 9, 16)
        - Exact fill means the squares must add up to n
        - Objective is to minimize the number of picks
        
        """

        dp = [float("inf")] * (n + 1)
        dp[0] = 0

        for total in range(1, n + 1):
            
            result = float("inf")
            for root in range(1, 10**4):

                if root ** 2 > total:
                    break
                # calculate how many picks to get to n
                candidate = dp[total - root ** 2] + 1

                result = min(result, candidate)

            dp[total] = result

        return dp[-1]

    def numSquares(self, n: int) -> int:

        result = 0
        while n >= 1:

            square = int(n ** (1/2))
            n -= square ** 2
            result += 1

        return result

if __name__ == "__main__":
    result = Solution().numSquaresBottomUp(n = 13)