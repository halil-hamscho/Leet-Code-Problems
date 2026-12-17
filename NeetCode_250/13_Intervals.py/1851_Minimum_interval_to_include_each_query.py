
"""

jth query in queries[j]
    - size of the smallest interval i such that
        lefti <= queries[j] <= righti

    2 conditions
        first find those intervals that
            lefti <= queries[j] <= righti
        
            then return the smallest interval (right - left + 1)

checking validity
    - sort intervals, binary search to find when lefti <= queries[j]
    or
    - one pass intervals, store then in a way that we can quickly search

    since intervals length <= 10^5, we should probably do binary search

    
Pattern: Sweeping Line with min heap

    For each query, moving from smallest to largest:

    1. Add newly reached intervals with start <= query
    2. Pop from the heap while the top interval has end < query
    3. Answer with the length at the top or -1 if the heap is empty

    Expired intervals can stay deeper in the heap. Once the top covers the query, you already have the shorest valid interval

Time: O(n log n + q log q)

- sort intervals: O(n log n)
- sort queries: O(q log q)
- heap operations at most n intervals (log n)

Space: O(n + q)
- min_heap at worst O(n) intervals
- indexed_queries: O(q) queries

Invariant: every interval that has started has been pushed once. After removing expired entries from the top,
the heap is eitehr empty or its top is the shortest interval convering the query

"""
import heapq

class Solution:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:

        intervals.sort()

        indexed_queries = [(original_index, integer) for original_index, integer in enumerate(queries)]

        indexed_queries.sort(key=lambda pair: pair[1])

        l = 0
        min_heap = []
        for original_index, integer in indexed_queries:

            # add intervals that are start <= query
            while l < len(intervals) and intervals[l][0] <= integer:
                int_size = intervals[l][1] - intervals[l][0] + 1
                heapq.heappush(min_heap, (int_size, intervals[l][1]))

            # remove intervals
            while min_heap and integer > min_heap[0][1]:
                heapq.heappop(min_heap)

            if min_heap:
                queries[original_index] = min_heap[0][0]
            else:
                queries[original_index] = -1

        return queries

if __name__ == "__main__":
    intervals = [[4,5],[5,8],[1,9],[8,10],[1,6]]
    queries = [7,9,3,9,3]
    result = Solution().minInterval(intervals, queries)
