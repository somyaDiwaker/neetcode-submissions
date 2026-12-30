"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(
            key = lambda interval : interval.start
        )
        if len(intervals) <= 1 :
            return True
        currInt = intervals[0]
        for interval in intervals[1::] :
            if interval.start < currInt.end :
                return False
            currInt = interval
        return True
