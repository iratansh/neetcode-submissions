"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # if there are overlapping meetings then return False
        if not intervals: return True
        
        intervals.sort(key=lambda x: x.start)
        prev_end = intervals[0].end

        for i in range(1, len(intervals)):
            curr_start = intervals[i].start
            curr_end = intervals[i].end

            if curr_start < prev_end:
                return False
            else:
                prev_end = curr_end
        return True