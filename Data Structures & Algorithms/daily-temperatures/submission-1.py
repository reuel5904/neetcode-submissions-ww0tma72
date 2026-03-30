class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)

        for index, temp in enumerate(temperatures):
            while stack and stack[-1][1] < temp:
                stackIdx, stackTemp = stack.pop()
                result[stackIdx] = index - stackIdx
    
            stack.append((index, temp))
        
        return result