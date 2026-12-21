"""
Given two binary strings a and b, return their sum as a binary string.


- Turn the binary numbers to int then add, then return result to binary

int() function converts strings
- base 2 (0, 1)
- base 10 (0 to 9)
- base 16 (hexadecimal)

binary string to int:
    - int(number, base)

int to binary string:
    f string
    - f"{num:b}"
"""

class Solution:
    def addBinaryPythonic(self, a: str, b: str) -> str:
        integer_a = int(a, 2)
        integer_b = int(b, 2)

        result = integer_a + integer_b
        return f"{result:b}"

    def addBinary(self, a: str, b: str) -> str:

        """
            1001
        +   1010
            ----
            2011
        carry 1
        10011

        2 in decimal is a 10 in binary

        the number of iterations is determined by the length of the longest binary string
        plus potentially one final carry

        n = max(len(a), len(b))

        each shift creates a new integer containing the remaining bits

        - first iteration copies approximately n bits
        - second iteration copies approximately n - 1 bits 

        n + (n - 1) + (n - 2) + ... + 1

        Factorial is multiplication
        Here is summation

        Integer Conversion: O(n)
        Repeated Bit Shifting: O(n^2)
        Reversing the list: O(n)
        Joining the Result O(n)
        Overall O(n^2)

        Space: O(n)

        To reduce to O(n) time, we can travese with pointers and extract each bit without repeatedly shifting an entire integer
        """

        integer_a = int(a, 2)
        integer_b = int(b, 2)
        mask = 1

        total = []
        carry = 0
        while integer_a > 0 or integer_b > 0 or carry > 0:

            result = (integer_a & mask) + (integer_b & mask) + carry

            if result == 3:
                result = 1
                carry = 1

            elif result == 2:
                carry = 1
                result = 0

            else:
                carry = 0

            total.append(str(result))

            integer_a >>= 1
            integer_b >>= 1

        total.reverse()

        return "".join(total)

    def addBinary(self, a: str, b: str) -> str:
        """
        Instead of doing bitwise shifting
        we can just simply keep a pointer for both lengths
        """
        a_p = 0
        b_p = 0

        total = []
        carry = 0

        while a_p < len(a) or b_p < len(b):

            if a_p < len(a):
               number += int(a[a_p])

            if b_p < len(b):
                number += int(b[b_p])  

            number += carry

            if number == 3:
                number = 1
                carry = 1

            elif number == 2:
                number = 0
                carry = 1

            else:
                carry = 0

            total.append(str(number))
            a_p += 1
            b_p += 1

        return "".join(total.reverse())


if __name__ == "__main__":
    result = Solution().addBinary(a = "11", b = "1")




    
        