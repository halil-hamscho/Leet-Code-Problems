"""
3 Sum is just
- fix a number, then do two sum on the rest

nums[left] + nums[right] == -nums[i]
- avoid duplicate triplets
"""
from collections import defaultdict
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        nums.sort()

        result = set()# [i, j, k]
        for i in range(len(nums)):
            seen = set()

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            for j in range(i + 1, len(nums)):
                #  nums[k] = -nums[i] - nums[j]
                needed = -nums[i] - nums[j]

                if needed in seen:
                    result.add((nums[i], nums[j], needed))

                seen.add(nums[j])
                    
        return [list(triplet) for triplet in result]

    def threeSumSort(self, nums):
        """
        sort and use a two pointer approach to save on memory
        
        nums[i] + nums[j] + nums[k] = 0

        - fix a number
                0   1   2   3 4 5
        nums = [-1, -1, 1, 0, 1, 2]
        i = 0
        l = 1
        r = 5

        3 Sum
            - 2 points + sort + fix a num

            sorting O(n log n) + searching O(n^2) upper bound O(n^2)


        Time: O(n^2)
        Space:
            - excluding output O(n) for Python Sorting
            for the output, it can be at worst k, where k at most triplets
            O(n^2)

        if we don't do the case of when calculation == 0
            while l < r and nums[l] == nums[l - 1]:
                l += 1
            while l < r and nums[r] == nums[r + 1]:
                r -= 1

            we can use a result set in this case
            
        [list(triplet) for triplet in result]
        """

        nums.sort()

        result = set()
        for i, value in enumerate(nums):

            if i > 0 and value == nums[i - 1]:
                    continue
             
            l = i + 1
            r = len(nums) - 1
            while l < r:

                calculation = value + nums[l] + nums[r]

                if calculation < 0:
                    l += 1

                elif calculation > 0:
                    r -= 1

                elif calculation == 0:
                    result.add((value, nums[l], nums[r]))
                    l += 1
                    r -= 1

                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

                    while l < r and nums[r] == nums[r + 1]:
                        r -= 1

        return 

if __name__ == "__main__":
    nums = [-1,0,1,2,-1,-4]
    result = Solution().threeSumSort(nums)