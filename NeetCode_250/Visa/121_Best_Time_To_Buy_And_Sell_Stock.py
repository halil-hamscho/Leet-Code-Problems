"""

Key Intuition: For each possible selling day, the best buying price is the lowest price seen so far

min_value tracks the lowest price
result tracks the largest profit found across all days

Time: O(n)
Space: O(1) space

"""

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        result = 0
        min_value = float("inf")

        for price in prices:
            min_value = min(min_value, price)

            result = max(result, price - min_value)

        return result
            
if __name__ == "__main__":
    prices = [7,1,5,3,6,4]
    sol = Solution()
    result = sol.maxProfit(prices)