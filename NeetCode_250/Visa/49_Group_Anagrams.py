from collections import defaultdict

"""

n = number of strings
k = maximum length of a string

Time: O(n x k log k)
Auxiliary Space: O(n x k)
Output: O(n)

Takeaway: Anagrams become identical when sorted
"""

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:

        hashmap = defaultdict(list)

        for string in strs:
            anagram = "".join(sorted(string))
            
            hashmap[anagram].append(string)

        return list(hashmap.values())
            

if __name__ == "__main__":
    strs = ["eat","tea","tan","ate","nat","bat"]
    sol = Solution()
    result = sol.groupAnagrams(strs)
    print(result)