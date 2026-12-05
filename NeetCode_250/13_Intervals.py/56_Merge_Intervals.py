"""
Pattern: Intervals 101

Scan: O(n)
Sorting: O(n log n)
Time Complexity: O(n log n)

Space: O(n)
- auxiliary O(1)
- output O(n)
"""

class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        merged = []

        for start, end in sorted(intervals):
            if not merged or start > merged[-1][1]:
                merged.append([start, end])
            else:
                merged[-1][1] = max(merged[-1][1], end)

        return merged


if __name__ == "__main__":
    intervals = [[1,3],[2,6],[8,10],[15,18]]
    result = Solution().merge(intervals)