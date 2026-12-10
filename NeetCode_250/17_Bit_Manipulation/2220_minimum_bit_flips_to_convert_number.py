class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:

        count = 0
        while start > 0 or goal > 0:
            