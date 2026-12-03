"""

Given a source string and several target strings, 
find the shortest prefix of the source containing enough copies of 
every character in each target. 
You can rearrange characters and leave extra characters unused.

Examples:

Source: "102120"

Target  Prefix Length
"11"        4           Explanation: "1021" contains two 1s
"002"       6           "102120" contains two 0's and one 2
"3"         -1              the source has no 3


T = Number of Targets
M = Maximum target length
S = source length

For each target, 
    - build Counter O(M)
    - scan source O(S)

Time: O(T x (M + S))

Space: O(T + M)
    - result stores T answers
    - Counter stores at most M distinct characters
        - each iteration replaces the previous counter
"""
from collections import Counter
class Solution:
    def shortest_prefix_containing_target(self, source, targets):
        result = []
        for target in targets:
            count = Counter(target)

            length = 0
            for char in source:
                if char in count:
                    count[char] -= 1

                    if count[char] == 0:
                        count.pop(char)

                length += 1

                if not count:
                    break

            if not count:
                result.append(length)
            else:
                result.append(-1)

        return result

if __name__ == "__main__":
    source = "102120"
    targets = ["11", "002", "3"]
    sol = Solution()
    result = sol.shortest_prefix_containing_target(source, targets)
    print(result)