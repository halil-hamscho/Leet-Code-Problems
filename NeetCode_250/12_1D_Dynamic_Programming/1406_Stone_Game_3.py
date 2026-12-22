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
"""

class Solution:
    def stoneGameIII(self, stoneValue: list[int]) -> str:

        dp = [0] * (len(stoneValue) + 1)
        dp[-1] = 0

        for i in range(len(stoneValue), -1, -1):
        