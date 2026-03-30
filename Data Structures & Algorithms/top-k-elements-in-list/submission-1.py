class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}
        bucketSort = [[] for i in range(len(nums) + 1)]
        result = []

        for num in nums:
            hashmap[num] = 1 + hashmap.get(num, 0)
        
        for key, value in hashmap.items():
            bucketSort[value].append(key)
        
        for i in range(len(bucketSort) - 1, -1, -1):
            for j in bucketSort[i]:
                result.append(j)
                if len(result) == k:
                    return result