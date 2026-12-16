"""

Meetings are allocated to rooms in the following manner:

1. unused room with the lowest number
2. no available rooms, meeting delayed until room is free. 
The delayed meeting should have the same duration as the original meeting ([2,7] converts to [5,10])
3. room becomes unused, earliest start time gets the room

endpoint is exclusive 
duration: (end - start)


- keep track of used/unused rooms
    - meeting takes lowest number
- keep track of count of meetings for each room
    - dictionary (0 to n - 1)
        key: value
        room: count

- min_heap to take care of lowest number
    if start < min_heap[0]

2 Heaps
    - getting the lowest unused meeting room (min room number)
    - acts like a placeholder heap (min end time)
        - we can while loop through it at every t point


Pattern:2 priority queues for 2 selection rules

- Release everything that's free at t, then choose the smallest room number

If nothing is free, advance to the earliest finish and retry the same meeting

Python:
    counts.index(max(counts)) handles the final tie because
        .index() returns the first matching position
"""
import heapq
class Solution:
    def mostBooked(self, n: int, meetings: list[list[int]]) -> int:

        meetings.sort()

        min_room = [] # room (0 to n - 1)
        counts = {}
        for i in range(n):
            min_room.append(i)
            counts[i] = 0

        heapq.heapify(min_room)

        min_end_time = [] # (end, room)
        t = meetings[0][0]
        i = 0
        while i < len(meetings):

            t = max(t, start)

            start, end = meetings[i]
            duration = end - start

            # at time t, add back rooms that are available again 
            while min_end_time and t >= min_end_time[0][0]:
                _, room = heapq.heappop(min_end_time)

                heapq.heappush(min_room, room)

            if not min_room:
                # no rooms available
                t = min_end_time[0][0]
                continue

            lowest_number_room = heapq.heappop(min_room)
            counts[lowest_number_room] += 1

            if start < t:
                end = t + duration    

            heapq.heappush(min_end_time, (end, lowest_number_room))

            i += 1

        # return the max count, if tie, return the min room
        return max(counts, key=lambda room: (counts[room], -room))


    def mostBooked(self, n: int, meetings: list[list[int]]) -> int:

        meetings.sort()

        min_room = [] # room (0 to n - 1)
        counts = [0] * n 
        for i in range(n):
            min_room.append(i)

        heapq.heapify(min_room)

        min_end_time = [] # (end, room)
        t = meetings[0][0]
        i = 0
        while i < len(meetings):

            start, end = meetings[i]
            t = max(t, start)
            duration = end - start
            
            # at time t, add back rooms that are available again 
            while min_end_time and t >= min_end_time[0][0]:
                _, room = heapq.heappop(min_end_time)

                heapq.heappush(min_room, room)

            if not min_room:
                # no rooms available
                t = min_end_time[0][0]
                continue

            lowest_number_room = heapq.heappop(min_room)
            counts[lowest_number_room] += 1

            if start < t:
                end = t + duration    

            heapq.heappush(min_end_time, (end, lowest_number_room))

            i += 1

        # return the max count, if tie, return the min room
        return counts.index(max(counts))



if __name__ == "__main__":
    n = 2
    meetings = [[0,10],[1,5],[2,7],[3,4]]
    result = Solution().mostBooked(n, meetings)



            
        