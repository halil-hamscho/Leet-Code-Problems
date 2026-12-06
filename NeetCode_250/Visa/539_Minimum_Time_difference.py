"""

2 ways to go around clock
difference + other way = 1440 minutes

min(difference, 1440 - difference)

sort the array
(hour, minute)

Since the clock is circular there is an edge case where
00:00, ..., 23:59

the min is actually 1 minute since 00:00 and 23:59 are 1 minute apart

Pattern: Sorting followed by an adjacent comparison scan, with circular distance handling
"""

class Solution:
    def findMinDifference(self, timePoints: list[str]) -> int:

        timePoints.sort()

        result = float("inf")
        for i, timePoint in enumerate(timePoints):
            hour1, minute1 = timePoint.split(":")

            if i + 1 < len(timePoints):
                hour2, minute2 = timePoints[i + 1].split(":")

            else:
                hour2, minute2 = timePoints[0].split(":")

                minute1, minute2 = minute2, minute1
                hour1, hour2 = hour2, hour1

            hour_diff = int(hour2) - int(hour1)
            min_diff = int(minute2) - int(minute1)

            difference = (hour_diff * 60) + min_diff

            time = min(difference, 1440 - difference)
            result = min(result, time)

        return result

    def findMinDifference(self, timePoints: list[str]) -> int:
        minutes = []
        for timePoint in timePoints:
            hour, minute = map(int, timePoint.split(":"))
            minutes.append(hour * 60 + minute)

        # now it is a minutes array
        minutes.sort()
        result = 1440 - (minutes[-1] - minutes[0])

        for i in range(1, len(minutes)):
            difference = minutes[i] - minutes[i - 1]
            result = min(result, difference)

        return result
if __name__ == "__main__":
    timePoints = ["00:00","23:59","03:45"]
    result = Solution().findMinDifference(timePoints)