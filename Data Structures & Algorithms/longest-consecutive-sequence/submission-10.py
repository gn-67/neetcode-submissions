class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #we can iterate through the numbers
        #and we can check if there exists an num in nums that is one less than the current number, which means this is not the smallest number in the sequence
        #we can use a set for O(1) lookups
        #then once we find a valid num, we can increment until we don't find a value in nums, and update our seqlength



        best = 0

        numSet = set(nums)

        for num in nums:
            if num - 1 in numSet:
                continue
            
            i = num
            while i in numSet:
                i += 1
            
            best = max(best, i - num)
        
        return best

        