from typing import List

from collections import defaultdict

"""
Subarray Sum Equals to K -> Prefix Hashmap

As I scan the array, I keep a running prefix sum and a hashmap that 
counts how often each earlier prefix sum occurred

at index i, look up running_sum - k
each occurence represnts

"""

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_count = defaultdict(int)
        prefix_count[0] = 1

        running_count = 0
        result = 0
        for num in nums:
            running_count += num

            result += prefix_count.get(running_count - k, 0)

            prefix_count[running_count] += 1

        return result

    def subarraySum2(self, nums, k):
        prefix_counts = {}
        prefix_counts[0] = 1

        result = 0
        curr_sum = 0
        for num in nums:
            curr_sum += num

            if curr_sum  - k in prefix_counts:
                result += prefix_counts[curr_sum - k]

            if curr_sum not in prefix_counts:
                prefix_counts[curr_sum] = 0

            prefix_counts[curr_sum] += 1

        return result

if __name__ == "__main__":
    result = Solution().subarraySum2(nums=[2,-1,1,2], k = 2)
