from typing import List
from collections import defaultdict

"""

Similar to 543 Diameter of a Binary Tree

In a BT, we only have node.left, node.right which by definition are the
2 largest paths

In a regular tree, each node can have many children

The longest tree diameter follows a simple path:

    A simple path cannot revisit a node, so we can use only 2 branches
    In other words, a path can enter a node through one branch and leave through one other branch

Same format, iterating through children, take the largest 2

At every node, find the two longest downward branches through different children
Combine them to get the longest path passing through that node

Then return only the longest branch, including the current node, for the parent to extend

diameter = max(diameter, largest + second_largest)
    - at every node, find the 2 longest downward branches through different children
    combine them to get the longest path passing through that node

then
return 1 + largest to return only the longest branch to the parent    
Time: O(V + E)
DFS visits each node once and checks each edge twice because the tree is undirected


"""

class Solution:
    def treeDiameter(self, edges: List[List[int]]) -> int:

        graph = defaultdict(list)
        for start, end in edges:
            # undirected graph, add each edge in both directions
            graph[start].append(end)
            graph[end].append(start)

        diameter = 0
        visited = set()
        def dfs(node):
            nonlocal diameter

            visited.add(node)
            largest = 0
            second_largest = 0

            for neighbor in graph[node]:
                if neighbor in visited:
                    continue

                height = dfs(neighbor) 

                if height > largest:
                    second_largest = largest
                    largest = height
                elif height > second_largest:
                    second_largest = height

            diameter = max(diameter, largest + second_largest)
        
            return 1 + largest

        # Start from any edge if edges exist
        if edges:
            dfs(edges[0][0])

        return diameter

if __name__ == "__main__":
    result = Solution().treeDiameter(edges = [[0,1],[1,2],[2,3],[1,4],[4,5]])


