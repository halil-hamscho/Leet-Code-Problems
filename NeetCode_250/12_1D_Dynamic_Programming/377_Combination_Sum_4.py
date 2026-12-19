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

        """
        Pattern and Clue: Memoized DFS for ordered counting
            You can reuse any number and different prefixes can leave the same remaining target

        State: dfs(remaining) returns the number of ordered completions. At zero, the current sequence is complete, so return 1

        Time: O(target x len(nums))
            - dfs(1)
            - dfs(2)
            ...

        Space: O(target)
            Ex. nums=[1] target = 100, call stack for recursion will be 100

        Python Takeaway: @cache reuses return values. Returing the count lets every caller use it, including callers
        that hit the cache
        
        """
    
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

    def combinationSum4BottomUp(self, nums: list[int], target: int) -> int:  

        """
        With Bottom Up, unbounded knapsack
        we already have the answer

        Same State, Same Recurrence. 
        we built up to the target starting from 0

        With Top Down, we start with target and then subtract
        
        """

        dp = [0] * (target + 1)
        dp[0] = 1
        
        for total in range(1, target + 1):
            for num in nums:
                if total - num >= 0:
                    dp[total] += dp[total - num]

        return dp[-1]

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