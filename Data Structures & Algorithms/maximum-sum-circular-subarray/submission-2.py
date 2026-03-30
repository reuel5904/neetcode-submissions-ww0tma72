class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        currMin, currMax, total = 0, 0, 0
        globalMin, globalMax = nums[0], nums[0]

        for num in nums:
            currMin = min(currMin + num, num)
            currMax = max(currMax + num, num)
            total += num
            globalMin = min(globalMin, currMin)
            globalMax = max(globalMax, currMax)
            print(currMin, currMax, total, globalMin, globalMax)
        
        return globalMax if globalMax < 0 else max(globalMax, total - globalMin)