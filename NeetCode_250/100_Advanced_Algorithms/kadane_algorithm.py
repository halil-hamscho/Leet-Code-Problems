"""

Kadane's algorithm is a greedy/dynamic programming algorithm that can be used 
on an array. It is used to calculate the maximum sum subarray ending
at a particular position and typically runs in O(n) time

Q: Find a non-empty subarray with the largest sum

Key Insight:
- a negative previous sum always makes the next number worse, so you can discard it
without reconsidering earlier starting positions


"""

# Runs O(n^2) since each inner lop does linear work
def bruteForce(nums):
    maxSum = float("-inf")

    for i in range(len(nums)):
        currSum = 0

        for j in range(i, len(nums)):
            currSum += nums[j]
            maxSum = max(maxSum, currSum)

    return maxSum

# Runs O(n), Space: O(1)
def kadane(nums):
    maxSum = nums[0]
    currSum = 0
    for num in nums:
        currSum = max(currSum, 0)
        currSum += num
        maxSum = max(maxSum, currSum)
    return maxSum

def kadaneV2(nums):
    maxSum = nums[0]
    currSum = 0
    for num in nums:
        if currSum < 0:
            currSum = 0
        currSum += num
        maxSum = max(maxSum, currSum)
    return maxSum

# Return the actual subarray
def slidingWindow(nums):
    maxSum = nums[0]
    currSum = 0
    maxL, maxR = 0, 0
    L = 0

    for R in range(nums):
        if currSum < 0:
            currSum = 0
            L = R

        currSum += nums[R]
        if currSum > maxSum:
            maxSum = currSum
            maxL, maxR = L, R

    return [maxL, maxR]