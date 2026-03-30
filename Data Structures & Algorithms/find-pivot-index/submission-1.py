class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefixSums = []
        total = 0

        for num in nums:
            total += num
            prefixSums.append(total)

        maxPrefix = prefixSums[-1]

        for i in range(len(prefixSums)):
            minPrefix = prefixSums[i - 1] if i > 0 else 0 
            diff = maxPrefix - minPrefix
            if diff == prefixSums[i]:
                return i
        
        return -1
