class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        globalMin = nums[0]
        globalMax = nums[0]
        currMin = 0
        currMax = 0
        total = 0

        for num in nums:
            currMin = min(num, currMin + num)
            currMax = max(num, currMax + num)
            total += num
            globalMin = min(globalMin, currMin)
            globalMax = max(globalMax, currMax)
        
        return globalMax if globalMax < 0 else max(globalMax, total - globalMin)