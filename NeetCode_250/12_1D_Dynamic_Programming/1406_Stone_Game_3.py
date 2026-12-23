"""


Integer Break and Coin Change
    - make one decision and then let a previously solved subproblem handle the rest

Same intuition but
- after making your decision, the remaining subproblem belongs to your opponent

So at index i, 3 decisions
    - take 1
    - take 2 
    - take 3

    But not just that, we also could incorporate Bob's potential performance into the decision

Decision Value = current reward - opponent's optimal advantage    

Time: O(n)
- n states
- each state evaluates at most three decisions

Space: O(n):
since dp array contains n + 1

Pattern: Adversarial DP
State: Maximum score advantage for the current player starting at index i

We defined a state relative to the current player

Mental Mode: make one decision, then subtract the optimal advantage of the opponent who inherits the remaining subproblem
"""

class Solution:
    def stoneGameIII(self, stoneValue: list[int]) -> str:

        dp = [0] * (len(stoneValue) + 1)

        for i in range(len(stoneValue) - 1, -1, -1):

            take_one = stoneValue[i] - dp[i + 1]
            take_two = take_one
            take_three = take_one

            if i + 2 <= len(stoneValue):
                take_two = stoneValue[i] + stoneValue[i + 1] - dp[i + 2]

            if i + 3 <=len(stoneValue):
                take_three = stoneValue[i] + stoneValue[i + 1] + stoneValue[i + 2] - dp[i + 3]

            dp[i] = max(take_one, take_two, take_three)

        if dp[0] > 0:
            return "Alice"
        elif dp[0] < 0:
            return "Bob"
        else:
            return "Tie"

    
        