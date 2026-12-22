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

Pattern: Optimal Substructure/First Choice DP

Intuition: Try every possible first decision, assume the remaining subproblem is solved optimally
and select the best combined result

Coin Change -> Pick a coin -> Remaining amount is the subproblem
Integer Break -> pick an integer -> remaining sum is the subproblem
Word Break -> pick a valid word -> remaining string is the subproblem
Decode Ways -> consume one or two digits -> remaining digits
House Robber -> Rob or Skip -> Remaining houses

Can I construct an optimal answer using optimal answers to smaller problems?
Will different decisions lead me to solve the same smaller problems repeatedly?

Time: O(n^2)
- outer loop O(n + 1)
- innner loop O(n - 1)

Space: O(n) for dp array

We don't need dp[j] * dp[i - j]

since every possible partition has a first number

n = 10

10 = 3 + 3 + 2 + 2
represent as
3 * dp[7]

since we explore every possible value of j, we will eventually encounter that first number
"""

class Solution:
    def integerBreak(self, n: int) -> int:

        dp = [0] * (n + 1)
        dp[2] = 1

        for i in range(3, n + 1):

            for j in range(1, i):
               dp[i] =  max(dp[i], j * (i - j), j * dp[i - j])

        return dp[-1]   

if __name__ == "__main__":
    result = Solution().integerBreak(10)
