"""
Given a string s, find the first non-repeating character in it and return its index. If it does not exist, return -1.

- keep track of instances (counts)
- keep track of indices

There can be multiple unique characters, but only one first unique character.
"""
from collections import defaultdict

class Solution:
    def firstUniqChar(self, s: str) -> int:
        """
        Here in Python 3.7+ the dictionary keeps insertion order, however this is an unintentional reliance on a language guarantee.
        """
        hashmap = {} # letter : (count, index)

        for i in range(len(s)):

            if s[i] not in hashmap:
                hashmap[s[i]] = (0, i)

            count, index = hashmap[s[i]]
            hashmap[s[i]] = count + 1, index

        for key in hashmap:

            count, index = hashmap[key]
            if count == 1:
                return index

        return -1 

    def firstUniqChar(self, s: str) -> int:
        """
        I maintain a hashmap mapping each character to its frequency and first occurence index
        After processing the string, I iterate through the hashmap and find the minimum
        index among characters that appear exactly once.

        Time: O(n)
        Space:(k) - since it is all lowercase O(26)
        
        """
        hashmap = {}

        for i in range(len(s)):

            if s[i] not in hashmap:
                hashmap[s[i]] = (0, i)

            count, index = hashmap[s[i]]
            hashmap[s[i]] = count + 1, index

        # Find all 1 count/unique characters and get the least
        smallest_index = float("inf")
        for count, index in hashmap.values():
            smallest_index = min(smallest_index, index)

        return smallest_index

    def firstUniqChar(self, s: str) -> int:
        """
        Since you still have access to the original string, 
        could you eliminate the need to store the index altogether 
        while maintaining the same complexity?

        2 Pass
        1: Count Frequencies
        2: Count first unique character

        - early return that is what we benefit from, as well as removing index from hashmap
        """
        hashmap = {}

        # Count Frequencies
        for i in range(len(s)):

            if s[i] not in hashmap:
                hashmap[s[i]] = (0)

            hashmap[s[i]] += 1

        # Find the first count 1 character
        for i in range(len(s)):

            if hashmap[s[i]] == 1:
                return i

        return -1

        


    

if __name__ == "__main__":
    result = Solution().firstUniqChar(s="leetcode")


            
            

            