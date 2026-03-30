class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        currSum = 0
        prefixSums = []

        for num in nums:
            currSum += num
            prefixSums.append(currSum)
        
        totalSum = prefixSums[-1]

        for i in range(len(prefixSums)):
            rightTotal = totalSum - prefixSums[i]
            leftTotal = prefixSums[i - 1] if i > 0 else 0
            if leftTotal == rightTotal:
                return i
        
        return -1