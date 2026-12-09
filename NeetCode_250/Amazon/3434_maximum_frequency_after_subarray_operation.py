from typing import List
"""

1. Select a subarray nums[i...j] 
2. Select an integer x and add x to all elements in nums[i...j]

Find the maximum frequency of the value k after the 

Pattern:
- enumerate each distinct v != k then use Kadane's algorithm to find
the window with the biggest net gain

- v += 1
- k -= 1
- everything else 0

Invariant: after processing i, count is the best gain for any non empty window

Kadane's Was key here since we: WHICH contiguous window gives me the biggest net gain?

- Try every single candidate
    for every candidate
        find it's largest gain

    keep the candidate with the largest gain

result + k_count

result already accounts for removing k items
"""
from collections import defaultdict

class Solution:
    def maxFrequency(self, nums: List[int], k: int) -> int:

        num_set = set()
        k_count = 0
        for num in nums:
            if num == k:
                k_count += 1
            else:
                num_set.add(num)

        # Iterate through options
        result = 0
        
        for value in num_set:
            maxCount = float("-inf")
            count = 0
            for num in nums:
                if count < 0:
                    count = 0

                if num == value:
                    count += 1
                elif num == k:
                    count -= 1

                maxCount = max(maxCount, count)

            result = max(result, maxCount)

        return result + k_count

if __name__ == "__main__":
    result = Solution().maxFrequency(nums = [2, 3, 10, 10, 4, 2, 5, 2, 10, 2, 3, 2], k = 10)

        