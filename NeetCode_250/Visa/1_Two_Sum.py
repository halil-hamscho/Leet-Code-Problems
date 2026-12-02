from collections import defaultdict

"""
Time: O(n)
Space: O(n)

Check for complement before inserting the current number

Invariant: Before processing the current element, the hashmap contains previously
encountered elements and their indices

If sorted, we can use two pointers to solve

"""

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashmap = {}
        for i in range(len(nums)):

            if target - nums[i] in hashmap:
                return [hashmap[target - nums[i]], i]

            hashmap[nums[i]] = i


if __name__ == "__main__":
    sol = Solution()
    result = sol.twoSum(nums=[2,7,11,15], target = 9)