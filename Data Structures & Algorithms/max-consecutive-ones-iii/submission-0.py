class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:
        countZeroes = 0
        left = 0
        longest = 0

        for right in range(len(nums)):
            if nums[right] == 0:
                countZeroes += 1
            
            while countZeroes > k:
                if nums[left] == 0:
                    countZeroes -= 1
                left += 1
            
            longest = max(longest, right - left + 1)
        
        return longest