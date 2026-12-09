from typing import List

"""
coins[i] = [l, r, c]
denotes that every bag from l to r contains c coins

return the maximum amount of coins you can obtain by collecting k consecutive bags

MAXIMUM AMOUNT IN A SUBARRAY OF LEN K

r - l = size
can we sort them?
"""

class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:

        coins.sort()

        max_amount = float("-inf")
        for l, r, c in coins:
            size = r - l
            if size 