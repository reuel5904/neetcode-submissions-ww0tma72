"""
1. Set a pointer  to the first element
2. Iterate through the array
3. If we encounter a value that isn't value:
    - swap it with pointer
"""

class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        if not nums:
            return 0

        start = 0 

        for i in range(len(nums)):
            if nums[i] != val:
                nums[start] = nums[i]
                start += 1
        
        return start

        