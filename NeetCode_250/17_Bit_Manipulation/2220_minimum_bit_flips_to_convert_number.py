class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:

        count = 0
        while start > 0 or goal > 0:
            if ((start ^ goal) & 1) == 1:
                count += 1

            start >>= 1
            goal >>= 1
        return count 

    def otherway(self, start, goal):

        distance = 0
        while start > 0 or goal > 0:
            xbit = start & 1
            ybit = goal & 1
            if xbit != ybit:
                distance += 1
            start >>= 1
            goal >>= 1
            
        return distance           