from typing import List

"""
Definition of Interval:

So in this case
- Intervals are not sorted
- End points are exclusive (<)

[(0, 5), (1, 6), (2, 3)]

We allocate rooms [5, 6]
when (2, 3) comes we notice that there is no available rooms, so we have to allocate another room

We utilize a min heap to tell us the earliest end date of a room, to see if we can allocate

Invariant: one heap entry per allocated room
    - len(heap) is the number of rooms

- reuse a room: pop its old end, push the new end time
- allocate a room: push the new end time

Invariant Cont: the min-heap holds one end time per allocated room
    If the earliest end is after the next start, every room is busy. Otherwise
    pop that end and push the new end to reuse the room. 

min_heap[0] reads the smallest end time without removing it
The < handles comparison endpoints correctly

Recognition Clue: when one room's end time can't tell you whether any room is free, 
track AVAILABILITY PER ROOM and check the earliest one

"""

import heapq

class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end

class Solution:
    def minMeetingRooms(self, intervals) -> int:

        intervals.sort(key=lambda interval: interval.start)

        min_heap = []
        heapq.heappush(min_heap, intervals[0].end)

        for interval in intervals:

            if interval.start < min_heap[0]:
                heapq.heappush(interval.end)
            else:
                heapq.heappop(min_heap)
                heapq.heappush(min_heap, interval.end)

        return len(min_heap)

if __name__ == "__main__":
    intervals = []
    interval0 = Interval(0, 5)
    interval1 = Interval(1, 6)
    interval2 = Interval(2, 3)
    intervals.append(interval0)
    intervals.append(interval1)
    intervals.append(interval2)

    result = Solution().minMeetingRooms(intervals)
