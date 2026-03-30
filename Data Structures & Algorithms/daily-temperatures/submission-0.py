class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        N = len(temperatures)
        stack = []
        result = [0] * N

        for i, temp in enumerate(temperatures):
            while stack and temp > stack[-1][1]:
                pastIndex, pastTemp = stack.pop()
                result[pastIndex] = i - pastIndex

            stack.append((i, temp))
        
        return result