"""
Input is not sorted

return the minimum # of intervals you ned to remove to make the rest of intervals
non-overlapping

- sort
- one pass, check for overlappingness

In this case

Invariant: last_end is the end of the most recently kept interval

Sort by end time in order to keep the earliest-finishing as the greedy choice

Time: O(n log n)
- sorting
- then one pass

Space: O(n)
the slice intervals[1:] creates a new list with n - 1 references to the existing itnervals

Pattern: Greedy interval scheduling, minimizing removals is equivalent
to maximizing how many intervals you keep

Why earliest finish works: you can swap the first interval in an optimal schedule
for one that finishes earlier

Invariant: last_end is the end of the last interval youkept
- skipping conflict leaves it unchaged

Start equal to last_end is allowed since endpoints were exclusive
ex. [1,2], [2,3] does not mean overlap

An earlier finish leaves at least as much room for the rest of the schedule

key=lambda interval: interval[1] sorts by end
.sort() mutates the list, and slicing creates a new list

"""
class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:

        intervals.sort(key=lambda interval: interval[1])

        removals = 0

        last_end = intervals[0][1]

        for new_start, new_end in intervals[1:]:

            if new_start < last_end:
                removals += 1

            elif new_start >= last_end:
                last_end = new_end 

        return removals 

if __name__ == "__main__":
    result = Solution().eraseOverlapIntervals(intervals=[[1,8], [2, 3], [3, 4]])
    print(result)