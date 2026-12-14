class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        #so whenever we encounter a warmer day, we need to add to the result all the diffeerences between that warmer day and the previous day
        #we can use a stack data structure so we can keep a rising count in order and pop from teh stack whenever we encounter a higher temperature

        stack = []
        result = [0] * len(temperatures)
        for index, temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                t, i = stack.pop()
                result[i] = index - i
            stack.append([temp, index])
        return result
                
        