class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        bucketSort = [[] for i in range(len(nums) + 1)]
        result = []

        for num in nums:
            frequency[num] = frequency.get(num, 0) + 1
        
        for key, value in frequency.items():
            bucketSort[value].append(key)
        
        for i in range(len(bucketSort) - 1, -1, -1):
            for j in bucketSort[i]:
                result.append(j)
                if len(result) == k:
                    return result