"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        maxMeetings = 0
        intervals.sort(key = lambda interval : interval.start)
        endtimes = []
        for interval in intervals :
            while endtimes and endtimes[0] <= interval.start :
                heapq.heappop(endtimes)
            heapq.heappush(endtimes, interval.end)
            maxMeetings = max(maxMeetings, len(endtimes))
        return maxMeetings
        
        