"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, meetings: List[Interval]) -> int:
        meetings.sort(key=lambda x: x.start)

        rooms = []

        for meeting in meetings:
            if rooms and rooms[0] <= meeting.start:
                heapq.heappop(rooms)

            heapq.heappush(rooms, meeting.end)

        return len(rooms)
        
        