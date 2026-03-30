class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        maxSum = nums[0]
        currSum = 0
        N = len(nums)

        for i in range(N):
            currSum = max(currSum, 0)
            currSum += nums[i]
            maxSum = max(maxSum, currSum)
        
        return maxSum