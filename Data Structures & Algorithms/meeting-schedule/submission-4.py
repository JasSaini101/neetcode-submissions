"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:


        ints = sorted(intervals, key=lambda interval: interval.start)


        for i in range(len(ints) - 1):
            #skip first & last one

            start = ints[i + 1].start
            end = ints[i].end

            if start < end:
                return False

        return True