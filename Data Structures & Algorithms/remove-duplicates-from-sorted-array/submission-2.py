"""
1. Have a pointer on the first element, and a pointer in the second element
2. Iterate through the second pointer:
    - if the second pointer is not the same as the first pointer:
        swap the second pointer with first pointer + 1
        increase first pointer to be where the next position is

"""

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        left = 0

        for i in range(1, len(nums)):
            if nums[i] != nums[left]:
                nums[left + 1] = nums[i]
                left += 1
        
        return left + 1
                