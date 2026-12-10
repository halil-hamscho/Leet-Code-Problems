from typing import List
"""

- Start anchor: [l, l + k - 1]

- End anchor: [r - k + 1, r]

The solution would either start at the first element of some interval
or end at the last element of some interval


Anchors tell you which windows to check

Prefix sum lets you score each window without scanning all its intervals again

Sweeping Line Problem
- moving left to right through positions where something changes
- you sort the positions, then keep a running value as you pass them

A line sweep updates a running value as it passes each boundary

When you see an interval problem ask:
    "What changes at each boundary
    What do I need to keep track of as I move across it"

    
In this problem, however, due to the large values
one cannot calculate the number naively. Instead, we need to leverage prefix sum and binary search to make the calculations more
efficient.

Approach:
- sort coins and calculate prefix sum of coins (r - l + 1) * c

Due to the nature that the coins are constant in a given interval, it is guranteed
that the desired interval of size k will have the entire left-most interval or right most interval
unless k is not enough to conver an entire interval.


"""
class Solution:
    def maximumCoins(self, coins: List[List[int]], k: int) -> int:

        """
        TLE since
        score() scans all n intervals for each of the 2n candidate windows
        That makes the solution O(n^2)
        """
        coins.sort()

        def score(window_start, window_end):
            total = 0
            for l, r, c in coins:
                overlap_start = max(l, window_start)
                overlap_end = min(r, window_end)
                bags = max(0, overlap_end - overlap_start + 1)
                total += bags * c

            return total

        result = float("-inf")

        for l, r, _ in coins:
            start_anchored = (l, l + k - 1)
            end_anchored = (r - k + 1, r)

            anchor_start = score(start_anchored[0], start_anchored[1])
            anchor_end = score(end_anchored[0], end_anchored[1])
            result = max(result, max(anchor_start, anchor_end))

        return result

    def maximumCoins(self, coins: List[List[int]], k: int) -> int:
        """
        Sorting: puts intervals in bag order

        Binary Search: finds the interval where you stop counting

        Prefix Sum: gives you the combined co`ins from all earlier intervals

        bisect_right(starts, target) - 1 moves back one array index
            - if an interval starts exactly at target, that interval is included in the lookup

        window_start - 1 moves back one bag position
            since coins_through() counts inclusively, this gives you the prefix total before the window

        Ex. for window [5,8] 
            you substract the total through bag 4 from the total through bag 8 leaving bags 5 through 8 inclusive
        
        bags = min(target, right) - left + 1
        stop at the target or the end of the interval, whichever one comes first
        For [8, 10] with target = 9
        you count bags 8, 9 thats 9 - 8 + 1 = 2
        """
        from bisect import bisect_right
        coins.sort()

        prefix = [0]
        starts = []
        for l, r, c in coins:
            interval_total = (r - l + 1) * c
            prefix.append(prefix[-1] + interval_total)
            starts.append(l)

        def coins_through(target):
            # means count every coin up to and including the target bag
            i = bisect_right(starts, target) - 1 # moves one interval index left
            if i < 0:
                return 0

            left, right, coins_per_bag = coins[i]
            # how many bags do we count from the selected interval
            # stop at whichever comes first, the target bag or the last bag in the interval
            bags = min(target, right) - left + 1
            return prefix[i] + bags * coins_per_bag

        def score(window_start, window_end):
            return coins_through(window_end) - coins_through(window_start - 1)
            # move one bag left 

        result = 0
        for l, r, _ in coins:
            start_anchored = (l, l + k - 1)
            end_anchored = (r - k + 1, r)

            result = max(result,
                         score(*start_anchored),
                         score(*end_anchored))

        return result





if __name__ == "__main__":
    coins = [[8,10,1],[1,3,2],[5,6,4]]
    k = 4
    result = Solution().maximumCoins(coins, k)




        




