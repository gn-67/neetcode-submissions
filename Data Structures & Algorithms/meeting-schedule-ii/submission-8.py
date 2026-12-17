"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        starts = sorted([x.start for x in intervals])
        ends = sorted([x.end for x in intervals])



        start = 0
        end = 0
        maxCount = 0
        count = 0

        while start < len(intervals):
            if ends[end] > starts[start]:
                count += 1
                start += 1
            else:
                count -= 1
                end += 1
            maxCount = max(count, maxCount)
        
        return maxCount
        