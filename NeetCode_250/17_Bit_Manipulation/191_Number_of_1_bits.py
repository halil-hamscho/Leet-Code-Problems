class Solution:
    def hammingWeight(self, n: int) -> int:
        """
        return the number of set bits in the binary representation
        
        I want to count the bit positions where n has a 1
        """
        count = 0
        while n > 0:
            if n & 1 == 1:
                count += 1
            n = n >> 1 

        return count

    def hammingWeight2(self, n):
        """
        This time instead of shifting n >> 1 right
        we shift the mask left 
        """
        count = 0
        mask = 1
        while mask <= n:
            if n & mask:
                count += 1
            mask << 1
        return count

if __name__ == "__main__":
    options = [11, 128]
    for option in options:
        result = Solution().hammingWeight(option)
        print(result)