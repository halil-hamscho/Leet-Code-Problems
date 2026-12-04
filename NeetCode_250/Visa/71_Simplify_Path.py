"""
"." curr directory
".." represents previous/parent directory
"//" or "///" are treated as single slash

path must start with single slash
directories within the path must be separated exactly by one slash
the path must not end with a slash unless it is the root
no single or double periods used to denote current or parent directories


Time: O(n)
Space: O(n)
"""

class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        path = path.split("/")
        print(path)
    
        for char in path:
            if char == "":
                continue
            elif char == ".":
                continue
            elif char == "..":
                if stack:
                    stack.pop()
                continue

            stack.append(char)

        string = "/" + "/".join(stack)
        return string

if __name__ == "__main__":
    path = "/../"
    sol = Solution()
    result = sol.simplifyPath(path)