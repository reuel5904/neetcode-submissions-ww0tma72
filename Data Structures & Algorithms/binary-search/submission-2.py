class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            midPoint = (left + right) // 2

            if nums[midPoint] < target:
                left = midPoint + 1
            elif nums[midPoint] > target:
                right = midPoint - 1
            else:
                return midPoint
        
        return -1