"""
Count the number of 1 bits that are in 
binary representation of integer 23

23 -> 10111
    10111 & 00001 = 00001

    01011 & 00001 = 00001

    00101 & 00001 = 00001

    00010 & 00001 = 00000

    00001 & 00001 = 00000

"""

def countBits(n):
    count = 0
    while n > 0:
        if n & 1 == 1:
            count += 1
        n = n >> 1 # right shift
    return count