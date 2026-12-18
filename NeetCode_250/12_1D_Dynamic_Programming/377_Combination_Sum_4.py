"""

Problem: return # of possible combinations that add up to target

Decisions:
    - at every point, you add from all the numbers in nums

State:
    - Curr_Sum

Recurrence:
    - continue adding to sum

Base Cases:
    - sum == target
"""

class Solution:
    def combinationSum4TopDown(self, nums: list[int], target: int) -> int:  
    
        #@cache
        def dfs(remaining):
            if remaining < 0:
                return 0

            if remaining == 0:
                return 1

            sum = 0
            for num in nums:
                sum += dfs(remaining - num)

            return sum

        return dfs(target)

    def combinationSum4LE(self, nums: list[int], target: int) -> int:
        """
        TLE
        """
        combinations = 0

        def dfs(sum):
            nonlocal combinations

            if sum > target:
                return
            
            if sum == target:
                combinations += 1
                return

            for num in nums:
                dfs(sum + num)

            return

        dfs(0)
        return combinations

if __name__ == "__main__":
    nums = [1,2,3]
    target = 4
    result = Solution().combinationSum4(nums, target)