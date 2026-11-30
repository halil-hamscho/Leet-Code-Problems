"""
Pattern: Expand Around Center

Time: O(n^2)
- O(n) possible centers
- O(n) potential expansions

Worst Case a string like "aaaa"

We avoid checking each subtring from scratch. Instead, we reuse the fact that
the inner substring is already a palindrome.

Space: O(1)

Every palindrome has either a single character center or a center between 2 characters

"""

class Solution:
    def countSubstrings(self, s: str) -> int:

        total = 0
        for i in range(len(s)):

            total += self.helper(i, i, s)

            total += self.helper(i, i + 1, s)

        return total


    def helper(self, l, r, s):

        count = 0
        while l >= 0 and r < len(s) and s[l] == s[r]:
            count += 1
            l -= 1
            r += 1

        return count

if __name__ == "__main__":
    s = "aaa"
    sol = Solution()
    result = sol.countSubstrings(s)
    print(result)


