"""

n piles of bananas
ith pile has piles[i] bananas

guards come back in  h hours

bananas-per-hour eating speed of k

return the minimum integer k such that she can eat all the bananas
within h hours

Bounds for K

Lower Bound for K
    eating speed of max (piles)
    - least amount of k

Higher Bound for K
    - min?, h / n
    or we can just do 1

Search Space:
    - we are searching for the min k




"""
import math

class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:

        l = 1
        r = max(piles)

        result = r
        while l <= r:

            k = (r + l) // 2

            hours = 0
            for p in piles:

                if hours > h:
                    break

                if p <= k:
                    hours += 1
                else:
                    hours += math.ceil(p / k)

            if hours > h: # too many hours, need higher k
                l = k + 1

            else: # try to lower k
                result = min(result, k)
                r = k - 1
                
                
        return result

if __name__ == "__main__":
    piles = [3,6,7,11]
    h = 8
    sol = Solution()
    result = sol.minEatingSpeed(piles, h)