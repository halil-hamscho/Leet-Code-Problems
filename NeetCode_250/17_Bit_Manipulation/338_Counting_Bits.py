"""
Given an integer n
- return array ans of length n + 1
for each i, ans[i] is the number of 1's in the binary representation of i
"""

class Solution:
    def countBits(self, n: int) -> list[int]:

        ans = []
        for i in range(n):
           ans.append(self.countOnes(i))

        return ans


    def countOnes(number) -> int:
        """
        Pass Number Return number of 1's
        """
        count = 0
        mask = 1
        while number > 0:
            if number & mask == 1:
                count += 1

            number >> 1
            
        return count
        