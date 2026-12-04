"""

Pivot Index
- strictly to the left of the index is equal
- strictly to the index's right


optimization


total = leftSum + pivotValue + rightSum

turns to 
rightSum = totalSum - leftSum - nums[i] (pivot)
this is why we only need the total and the running left sum to check each position

With Space Optimization
O(1)
Time: O(n)
Pattern: Running Prefix Sum
"""

class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        
        currSum = 0
        leftPrefix = []
        for n in nums:
            leftPrefix.append(currSum)
            currSum += n

        currSum = 0
        rightPrefix = []
        for i in range(len(nums) - 1, -1, -1):
            rightPrefix.append(currSum)
            currSum += nums[i]

        rightPrefix.reverse()
        for i in range(len(leftPrefix)):
            if leftPrefix[i] - rightPrefix[i] == 0:
                return i

        return -1

    def pivotIndex2(self, nums):
        # space optimized
        total_sum = sum(nums)
        currSum = 0
        left_prefix = []
        for i in range(len(nums)):
            
            left_prefix.append(currSum)
            currSum += nums[i]

            rightSum = total_sum - currSum
            if rightSum == left_prefix[-1]:
                return i

        return -1
if __name__ == "__main__":
    sol = Solution()
    result = sol.pivotIndex2(nums = [1,7,3,6,5,6])