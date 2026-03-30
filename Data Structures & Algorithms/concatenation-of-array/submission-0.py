class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = [] 

        i = 2

        while i > 0:
            for number in nums:
                ans.append(number)
            i -= 1
        
        return ans