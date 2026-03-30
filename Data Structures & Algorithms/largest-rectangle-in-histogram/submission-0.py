class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        N = len(heights)
        stack = []
        maxArea = 0

        for index, height in enumerate(heights):
            start = index
            while stack and height < stack[-1][1]:
                stackI, stackH = stack.pop()
                width = index - stackI
                area = stackH * width
                maxArea = max(maxArea, area)
                start = stackI

            stack.append((start, height))
        
        while stack:
            index, height = stack.pop()
            width = N - index
            maxArea = max(maxArea, width * height)
        
        return maxArea
        
