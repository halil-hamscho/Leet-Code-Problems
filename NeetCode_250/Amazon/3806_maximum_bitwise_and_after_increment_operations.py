
from typing import List
"""
Start at the highest possible bit index
then iterate down to 0

We want to maximize the bitwise AND of a subset of size m after at most
k increment operations

Key AND Property
- A bit is 1 in the AND result only if all m chosen numbers have that bit = 1

- so instead of directly modifying numbers, we build the AND answer bit by bit from the
most significant bit to the least significant bit

For every bit:
    - Can we make atleast m numbers have this bit set using <= k increments?
    If yes, we keep that bit

target is the candidate AND we are testing
upgraded is the one number we are changing to meet the target
    - it starts at original x

we do
target = curr | ( 1 << b)

Can I afford this new bit while keeping all bits I've already
decided to keep?

target = the full set of bits you're asking the budget check to support


FINALLY:

We are trying to turn bits from 30 down to 0
keeping each bit if we can afford it together with the bits we already kept

We are maximizing the value of the bits we turn on.

For example, 1000 is worth 8, while 0111 is worth 7, even though it has three 1s

Bit Index 3 2 1 0
Bit Value 8 4 2 1
curr      0 1 1 0

We accepted bit 2 giving 0100 (4)
then we checked whether we could keep bit 2 and also turn on bit 1, that passed
giving 0110 (4 + 2 = 6)
"""
class Solution:
    def maximumAND(self, nums: List[int], k: int, m: int) -> int:
        """
        For one target, compute one upgrade cost for every x, then add the m smallest costs

        Picking the cheapest numbers to upgrade, which may be different from the smallest numbers in num

        if total is <= k, keep the new bit with cur = target, then repeat for the next bit
        """

        cur = 0

        for b in range(30, -1, -1):
            target = cur | (1 << b) # trying a new bit with what we already have

            costs = []
            for x in nums:
                upgraded = x

                for i in range(30, b - 1, -1):
                    mask = 1 << i
                    required = (target & mask) != 0
                    missing = (upgraded & mask) == 0

                    if required and missing:
                        block_size = 2 ** i
                        current_block = upgraded // block_size
                        upgraded += (current_block + 1) * block_size

                costs.append(upgraded - x)

            costs.sort()
            if sum(costs[:m]) <= k:
                cur += target

        return cur
    
    def maximumAND(self, nums: List[int], k: int, m: int) -> int:
        """
        Optimized Version

        suffix_mask answers "Which part of x are we replacing?"

        The subtraction answers "How much does that replacement cost?

        x = 19 (10011)
        target = 12 (01100)
        the highest required bit that x is missing is bit 3, the 8 bit
        so the suffix covers bit 3 and everything to the right

        x           1 | 0011
        target      0 | 1100
        suffix_mask 0 | 1111

        ANDing with the mask extracts the right size. It keeps each bit where the mask has a 1 and clears the rest

        x & suffix_mask = 00011 = 3
        target & suffix_mask = 01100 = 12

        original = 16 + 3 = 19
        upgraded = 16 + 12 = 28
        cost = 12 - 3 = 9
        """

        cur = 0
        for b in range(30, -1, -1):
            target = cur | (1 << b)
            costs = []

            for x in nums:

                missing = target & ~x

                if missing == 0:
                    costs.append(0)
                    continue

                suffix_mask = (1 << missing.bit_length()) - 1

                costs.append((target & suffix_mask) - (x & suffix_mask))

            costs.sort()
            if sum(costs[:m]) <= k:
                cur = target

        return cur 
            

    
            


