"""
Decisions:
    - keep number
    - use dp[number] to get a better product


dp[i] = the best product at that number
dp[7] = 3 + 3 + 2 = 12

Base Cases:
    - dp[2] = 1 + 1 = 1

i is the integer we are solving
j is the first number we split off
i - j is the remaining integer
"""

class Solution:
    def integerBreak(self, n: int) -> int:

        dp = [0] * (n + 1)

        dp[2] = 1

        result = 0

        for i in range(3, n + 1):
            j = 1
            
            candidate = 1
            while i - j > 0:
                candidate = max(candidate, max(j * (i - j), j * dp[i - j]))
                j += 1

            result = max(result, candidate)
            dp[i] = result

        return dp[-1]   

if __name__ == "__main__":
    result = Solution().integerBreak(10)
