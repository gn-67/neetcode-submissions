class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        #we iterate through, with a pointer starting at the left and right most side of the array
        #then we only move the smaller height pointer up, in hopes of greedily finding a better area
        #and we store the area in a variable and update it on each iteration


        left = 0
        right = len(heights) - 1
        maxArea = 0

        while left < right:

            area = min(heights[left], heights[right]) * (right - left)

            maxArea = max(maxArea, area)

            if heights[left] > heights[right]:
                right -= 1
            else:
                left += 1

        return maxArea

        