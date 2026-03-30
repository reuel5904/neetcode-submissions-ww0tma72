class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        N = len(nums)

        for i in range(N):
            difference = target - nums[i]
            if difference in hashmap:
                return [hashmap[difference], i]
            
            hashmap[nums[i]] = i

            """
    [3, 4, 5, 6] | target = 7

    7 - 3 = 4
    difference = 4
    hashmap = { 3: 0 }

    7 - 4 = 3
    difference = 3
    """
    


