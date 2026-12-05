"""
Essentially

Closing Brackets -1
Opening Brackets +1

We need to keep track of the largest deficit since when we swap
[ with ] it changes the running balance by 2

Ex. 
before: ]  ]  [  [ 
balance:-1 -2 -1 0

after:   [ ] [ ]
balance: 1 0 1 0 

minimum swaps follow this pattern:
Largest Deficit Minimum Swaps
0                   0
1                   1
2                   1
3                   2
4                   3

Time: O(n)
Space: O(1)

Pattern: Greedy Pattern using a running balance
Also Stack Approach with Space O(n)
Focus on brackets that do not have a match


"""
import math
class Solution:
    def minSwaps(self, s: str) -> int:

        min_counter = 0
        counter = 0
        for char in s:
            if char == "[":
                counter += 1
            elif char == "]":
                counter -= 1

            min_counter = min(min_counter, counter)

        return (abs(min_counter) + 1) // 2 

    def minSwaps2(self, s):
        """
        using a stack, we are counting the # of unmatched ]
        """
        stack = []
        for char in s:
            if char == "[":
                stack.append(char)
            elif stack and char == "]":
                stack.pop()

        return (len(stack) + 1) // 2

if __name__ == "__main__":
    s = "]]][[["
    result = Solution().minSwaps2(s)

            

            

        