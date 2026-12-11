"""

Implementing a solution with linear runtime and constant extra space

To regularly answer this
HashSet: O(n) Space

We can XOR the entire array

nums = [2, 2, 1]

result = 0
1 ^ 1 = 0

0 ^ 2 ^ 2 ^ 1 = 1

0 ^ 999 = 999
XOR basically leaves the number unchanged
"""

class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        result = 0
        for num in nums:
            result ^= num

        return result