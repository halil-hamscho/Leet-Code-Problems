"""
Control Flow is very important here

merging means updating new_start and new_end

Appending means putting a finished interval into the result

if curr_end < new_start: append the current interval as is. it lies entirely to the left

if new_end < curr_start: the pending interval is finished, append the pending interval first, then the current interval

otherwise the intervals overlap and expand the pending interval

"""
class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:

        new_start = newInterval[0]
        new_end = newInterval[1]

        merged = []
        inserted = False
        for curr_start, curr_end in intervals:

            if inserted or curr_end < new_start:
                merged.append([curr_start, curr_end])
            elif new_end < curr_start:
                merged.append([new_start, new_end])
                merged.append([curr_start, curr_end])
                inserted = True
            else:
                new_start = min(new_start, curr_start)
                new_end = max(new_end, curr_end)

        if not inserted:
            merged.append([new_start, new_end])
        return merged


if __name__ == "__main__":
    intervals = [[1,3],[6,9]]
    newInterval = [2,5]
    result = Solution().insert(intervals, newInterval)   