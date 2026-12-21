

1. Mask picks the position
2. Operator decides what you do with them

Mask Operations

Goal
----
Check which selected bits are on -> x & mask

Set selected bits -> x | mask

Clear selected bits -> x & ~mask

Toggle selected bits x ^ mask

Distinction:

x & mask tells you which selected bits are on

To ask "Are all of them on?" compare the result to the mask

(x & mask) == mask

NOTE:

The mask comes from the problem's rules

Ask "What does each bit represent, and what should a 1 mean?"

Where it comes from
-------------------
1. A position you're checking 

Ex. 1 << i selects position i

2. A group of things you care about

Ex. if bit 0 means read and bit 2 means delete, then
0b0101 selects those two permissions

3. A calculation on the inputs

Ex. x ^ y produces a mask whose 1's mask where
x and y differ. That's the hamming distance

ASK
"Bit i is 1 exactly when___?"

Binary String to Integer

    int(number, base)

        - base 2 (0, 1)
        - base 10 (0 to 9)
        - base 16 (hexidecimal)

Integer to Binary String

    f string
    f"{num:b}"