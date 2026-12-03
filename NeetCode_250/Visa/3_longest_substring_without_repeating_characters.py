"""

Time: O(n) since we add and remove to the set at most once
start and end pointers only move forward

Space: O(n) since if all characters are distinct, set contains n characters

invariant: the window s[start:end] contains no duplicates before adding s[end]
continue keeps the end fixed while we shrink the window until that character is valid
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        length = 0
        char_set = set()
        start, end = 0, 0
        while end < len(s):
            if s[end] in char_set:
                char_set.remove(s[start])
                start += 1
                continue

            char_set.add(s[end])
            length = max(length, end - start + 1)
            end += 1
            
        return length



if __name__ == "__main__":
    s = "pwwkew"
    sol = Solution()
    result = sol.lengthOfLongestSubstring(s)