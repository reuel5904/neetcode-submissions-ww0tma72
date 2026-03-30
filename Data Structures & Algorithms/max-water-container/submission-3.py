class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        maxWater = 0

        while left < right:
            container = (right - left) * min(heights[left], heights[right])
            maxWater = max(maxWater, container)
            if heights[right] < heights[left]:
                right -= 1
            else:
                left += 1
        
        return maxWater