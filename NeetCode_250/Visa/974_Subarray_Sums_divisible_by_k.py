"""
Given an integer array nums and an integer k, 
return the number of non-empty subarrays that have a sum divisible by k.

560: How many previous prefixes equal
currentPrefix - k

974: How many previous prefixes have remainder 
currentPrefix % k

Intuition: if 2 prefix sums have the same remainder, substracting them cancels the remainder, leaving
a multiple of k

Ex. k = 5
17 = 3(5) + 2
7 =  2(5) + 2
17 - 7 = 2(5) = 10

Time: O(n) traverse nums
Space: O(min(n + 1, k))
- map stores distinct remainders
- there are only k possibel remainders o through k - 1
- encounter at most n + 1 prefixes
"""
from collections import defaultdict
class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        prefix_map = defaultdict(int)
        prefix_map[0] = 1

        curr_sum = 0
        result = 0
        for num in nums:
            curr_sum += num

            if curr_sum % k in prefix_map:
                result += prefix_map[curr_sum % k]

            prefix_map[curr_sum % k] += 1

        return result


if __name__ == "__main__":
    sol = Solution()
    result = sol.subarraysDivByK(nums = [4,5,0,-2,-3,1], k = 5)