from typing import List
"""
Given an array of integers nums and an integer k, return the total number of subarrays whose sum equals to k.

A subarray is a contiguous non-empty sequence of elements within an array.


My running sum is everything from the beginning to here.
To leave a subarray totaling k, how much would I need to remove from the beginning

current_sum - k

counts[current_sum - k] how many valid starting points do I have for this ending position
"""
from collections import defaultdict
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        counts = defaultdict(int)
        current_sum = 0
        result = 0
        for num in nums:
            
            current_sum += num
            if current_sum - k in counts:
                result += counts[current_sum - k]

            counts[current_sum] += 1
            
        return result



if __name__ == "__main__":
    nums = [1,1,1]
    k = 2
    sol = Solution()
    result = sol.subarraySum(nums, k)        