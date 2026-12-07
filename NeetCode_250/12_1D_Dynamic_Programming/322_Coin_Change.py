"""
State:

dp[i] = minimum # of coins needed to make the remaining amount

Decisions:

Select any coin and substract its value

Base Case(s):

zero remaining requires zero coins

Invalid State:
negative remaining returns infinity

Pattern: Unbounded Knapsack
"""

class Solution:
    def coinChangeTopDown(self, coins: list[int], amount: int) -> int:

        memo = {0:0}
        def dfs(remaining):

            if remaining < 0:
                return float("inf")

            if remaining in memo:
                return memo[remaining]

            result = []
            for coin in coins:
                result.append(dfs(remaining - coin))

            min_coins = min(result) + 1

            memo[remaining] = min_coins

            return memo[remaining]

        dfs(amount)
        if memo[amount] != float("inf"):
            return memo[amount]
        else:
            return -1 

    def coinChangeBottomUp(self, coins: list[int], amount: int) -> int:

        """
        Top Down -> Start with Amount then get to 0
        Bottom Up -> Start with 0

        dp[i] = current minimum remaining # of coins
        
        i - coin: identifies the smaller problem
        dp[i - coin]: provides the answer to that smaller problem

        Time: O(A x C) 
        A states
        C work per state

        Space: O(A) avoids recursive stack
        """

        dp = [float("inf")] * (amount + 1)
        dp[0] = 0

        for i in range(1, amount + 1):
            result = float("inf")
            for coin in coins:
                if i - coin >= 0:
                    result = min(result, dp[i - coin])

            dp[i] = result + 1

        min_counts = dp[amount]
        return min_counts if min_counts != float("inf") else -1

if __name__ == "__main__":
    coins = [1, 5]
    amount = 10
    sol = Solution()
    result = sol.coinChangeBottomUp(coins, amount)