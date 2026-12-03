""""

before l -> all 0s
from l to before i -> all 1s
from i through r -> unprocessed
after r -> all 2s

Pattern: three pointer partitioning
Dutch National Flag Algorithm
- l where 0 belongs
- r where the next 2 belongs
- i is the current value

- note, we increase i when 0 and not on r since there is no value that requires processing
"""
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        0 = red
        1 = white
        2 = blue
        """

        l = 0
        r = len(nums) - 1
        i = 0
        while i <= r:
            if nums[i] == 0:
                nums[i], nums[l] = nums[l], nums[i]
                l += 1
                i += 1
            elif nums[i] == 1:
                i += 1
            elif nums[i] == 2:
                nums[i], nums[r] = nums[r], nums[i]
                r -= 1

        return nums
                

if __name__ == "__main__":
    nums = [2,0,2,1,1,0]
    sol = Solution()
    result = sol.sortColors(nums)
    print(result)