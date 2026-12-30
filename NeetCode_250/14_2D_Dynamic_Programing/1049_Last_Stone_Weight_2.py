class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        """
        At every interation
        processed_sums contains all achievable subset sums using the stones
        processed so far, bounded by our target

        2 Decisions
        - for every stone
            1. Exclude it: retain the existing sums
            2. Include it: add its weight to every previously achievable sum


        Maximizing the smaller partition is mathematical

        Since total is constant, maximizing S minimizes the difference, provided S <= total // 2

        smaller partition = S
        Larger Partition = total - S

        Difference = (total - S) - S

        We can translate the smashing stones problem into a partition problem because

        consider four stones
        a, b, c, d
        x = a - b
        y = c - d

        result = x - y
        we can expand it
        result = (a - b) - (c - d)
        every original stone appears exactly once
        every original stone has either a positive or negative sign
        this happens regardless of smashing order

        
        """

        total = sum(stones)
        target = total // 2

        possible_sums = {0}

        for stone in stones:

            subset = set()
            for p_sum in possible_sums:

                if p_sum + stone > target:
                    continue

                subset.add(p_sum + stone)

            possible_sums.update(subset)

        return total - 2 * max(possible_sums)


if __name__ == "__main__":
    stones = [2,7,4,1,8,1]
    stones2 = [31,26,33,21,40]
    result1 = Solution().lastStoneWeightII(stones)
    result2 = Solution().lastStoneWeightII(stones2)
    print(result1)
    print(result2)
