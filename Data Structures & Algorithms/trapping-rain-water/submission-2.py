class Solution:
    def trap(self, height: List[int]) -> int:
        N = len(height)
        left = 0
        right = N - 1
        leftMax = height[left]
        rightMax = height[right]
        result = 0

        while left < right:
            if height[left] < height[right]:
                left += 1
                leftMax = max(leftMax, height[left])
                result += leftMax - height[left]
            else:
                right -= 1
                rightMax = max(rightMax, height[right])
                result += rightMax - height[right]
        
        return result