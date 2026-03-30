class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        countZeroes = 0
        left = 0
        maxOnes = 0

        for right in range(len(nums)):
            if nums[right] == 0:
                countZeroes += 1
            
            if countZeroes > k:
                if nums[left] == 0:
                    countZeroes -= 1
                left += 1

            maxOnes = max(maxOnes, right - left + 1)
        
        return maxOnes