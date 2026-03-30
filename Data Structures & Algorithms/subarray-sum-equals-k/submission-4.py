class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        subarraySum = 0
        result = 0
        hashmap = { 0 : 1 }

        for num in nums:
            subarraySum += num
            target = subarraySum - k

            if target in hashmap:
                result += hashmap[target]
            
            hashmap[subarraySum] = hashmap.get(subarraySum, 0) + 1

        return result
