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
            else:
                result += 0
            
            hashmap[prefixSum] = 1 + hashmap.get(prefixSum, 0)
        
        return result