"""

Problem: partition array into two subsets, sum must equal

Decisions:
    - 2 buckets
        - take num, skip next
        - skip num, take next

State:
    - index i
    - current sum bucket??
    - sum(nums[:i + 1]) - bucket_1_sum?
    sum of bucket 1 and sum of bucket 2

Base Cases:
    - out of numbers (i == len(nums))
    - overshot the target current_sum > target
    - success case remaining == 0

Recurrence:

Note:
    - value we want to check
    sum is total
        if total % 2 == 0
            then target = total // 2

The clue was that finding one subset with exactly half the total determines the other subset

target initializes the search and each take updates the current remaining
"""

class Solution:
    def canPartition(self, nums: list[int]) -> bool:

        """
        Top Down Dynamic Programming with memoization

        full problem dfs(0, target) and recursively solve the smaller subproblems
        @cache remembers the answer for each (i, remaining) pair
        
        """
        total = sum(nums)
        if total % 2 != 0:
            return False

        target = total // 2

        memo = {}

        def dfs(i, remaining):
            if remaining == 0:
                return True

            if i == len(nums) or remaining < 0:
                return False

            key = (i, remaining)
            if key in memo:
                return memo[key]

            result = dfs(i + 1, remaining - nums[i]) or dfs(i + 1, remaining)
            memo[key] = result
            return result

        return dfs(0, target)

    def canPartition2(self, nums: list[int]) -> bool:
        """
        Bottom Up Approach (Tabulation)

        dp[i] contains every nonnegative amount that can remain after considering the first i numbers

        Complexity O(n * target) because we keep all the rows

        the clue for 0/1 knapsack is that you're choosing a subset of items, each item can be used
        at most once

        and each choice changes a running total that needs to meet a target or stay within a limit

        In Partition equal subset sum
        putting a number in a bucket A means take it, putting it in bucket B means skip

        Each array position gets one decision
        Bucket A needs to hit exactly total // 2

        DP can save work because different choices can lead to the same state

        [1, 2, 3] taking 3 or 1, 2
        """
        total = sum(nums)
        if total % 2 != 0:
            return False

        target = total // 2

        dp = [set() for _ in range(len(nums) + 1)]
        dp[0].add(target)

        for i in range(1, len(nums) + 1):
            for remaining in dp[i - 1]:
                if remaining - nums[i - 1] >= 0:
                    dp[i].add(remaining - nums[i - 1])

                dp[i].add(remaining)

        return 0 in dp[-1]
  
if __name__ == "__main__":
    result = Solution().canPartition2(nums=[1,5,11,5])

        
        