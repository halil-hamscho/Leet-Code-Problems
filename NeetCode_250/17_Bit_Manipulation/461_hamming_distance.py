
"""
Given two integers x and y, return the Hamming Distance between them

number of positions at which the corresponding bits are different


the mask is &1 since it clears all bits except for the rightmost bit of the XOR result
if it's 1, the two bits differ
"""

class Solution:
    def hammingDistance(self, x: int, y: int) -> int:


        count = 0
        while x > 0 or y > 0:
            if ((x ^ y) & 1) == 1: # different
                count += 1

            x >>= 1
            y >>= 1

        return count

if __name__ == "__main__":
    result = Solution().hammingDistance(1, 4)
    print(result)