class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefixSum = 0
        result = 0
        hashmap = { 0: 1 }

        for num in nums:
            prefixSum += num
            diff = prefixSum - k

            if diff in hashmap:
                result += hashmap[diff]
            
            hashmap[prefixSum] = hashmap.get(prefixSum, 0) + 1
        
        return result