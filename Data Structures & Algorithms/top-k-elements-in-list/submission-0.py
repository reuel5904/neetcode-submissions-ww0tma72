class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        N = len(nums)
        frequency = {}
        array = []

        for i in range(N):
            frequency[nums[i]] = 1 + frequency.get(nums[i], 0)
        
        for key, value in frequency.items():
            array.append([value, key])
        array.sort()

        result = []
        while len(result) < k:
            result.append(array.pop()[1])
        return result
                