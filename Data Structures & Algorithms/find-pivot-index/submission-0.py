class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        prefixSums = []
        total = 0

        for num in nums:
            total += num
            prefixSums.append(total)

        preRight = prefixSums[len(prefixSums) - 1]

        for left in range(len(prefixSums)):
            preLeft = prefixSums[left - 1] if left > 0 else 0
            diff = preRight - preLeft

            if diff == prefixSums[left]:
                return left

        return -1