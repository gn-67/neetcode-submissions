class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:


        #sort by start time
        #iterate over start times, starting from the second interval
        #if the start time of the second interval is before the end time of the first interval, we merge by taking the larger end time
        intervals.sort(key = lambda x : x[0])
        result = [intervals[0]]

        for i in range(len(intervals[1:]) + 1):
            if intervals[i][0] <= result[-1][1]:
                result[-1][1] = max(result[-1][1], intervals[i][1])
            else:
                result.append(intervals[i])

        return result
        