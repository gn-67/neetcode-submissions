class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result = []

        #we can iterate over intervals after sorting by start time
        #when we encuonter an end time that is greater than our start time, we insert/merge by taking larger end time
        #few different cases we can encounter 
        #if the end time of our new interval is before the start time of the current interval, we know we can insert here, its only one interval
        #otherwise if our new interval starts before the current interval ends, they are overlapping so we merge
        #otherwise we just add the cur interval to result 

        for i in range(len(intervals)):
            if newInterval[1] < intervals[i][0]:
                result.append(newInterval)
                return result + intervals[i:]
            
            elif newInterval[0] > intervals[i][1]:
                result.append(intervals[i])

            else:
                #we need to merge
                newInterval = [min(newInterval[0], intervals[i][0]), max(newInterval[1], intervals[i][1])]
                #we need to check if this new interval overlaps with
        
        result.append(newInterval)
                
        return result 

        