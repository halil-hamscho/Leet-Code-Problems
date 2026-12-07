"""

This is a practice adaptation of a publicly reported task, 
not a confirmed question for your assessment.

For each positive integer, 
find the minimum number of terms that sum to it. 
Exactly one term must be `1`, `2`, or `3`. 
Every other term must come from `{4, 16, 64, 256, ...}`, 
meaning powers of two with an even exponent of at least two. 
Repeated terms are allowed. Return `-1` when no valid representation exists.

Suggested signature: `minimum_terms(nums: list[int]) -> list[int]`

Example: `nums = [3, 8, 14, 23]`

Expected result: `[1, -1, 4, 3]`

`3` uses one term. 
`8` has no valid representation. `14 = 2 + 4 + 4 + 4`. `23 = 3 + 16 + 4`.
"""

def minimum_terms(nums):
    result = []

    for num in nums:
        first_term = num % 4

        if first_term == 0:
            result.append(-1)
            continue

        remaining = num - first_term
        count = 1

        # Find the largest usable value: 4, 16, 64, ...
        power = 4
        while power * 4 <= remaining:
            power *= 4

        # Couunt copies, then process the leftover amoount
        while power >= 4:
            count += remaining // power
            remaining %= power
            power //= 4

        result.append(count)
        
    return result

if __name__ == "__main__":
    nums = [3, 8, 14, 23]
    result = minimum_terms(nums)