from typing import List

class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end

"""
Endpoints are exclusive (start < last_end) instead of =

Intervals are not sorted (sort by start time)

Because we sort by start time
each meeting that passes the overlap check ends at or after all the meetings

Time: O(n log n)
Space: O(n)
"""
class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

        if not intervals:
            return True

        intervals.sort(key=lambda interval: interval.start)

        last_end = intervals[0].end

        for interval in intervals[1:]:

            if interval.start < last_end:
                return False

            last_end = interval.end

        return True
