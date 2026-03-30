class Solution:
    def calPoints(self, operations: List[str]) -> int:
        stack = []
        total = 0

        for ops in operations:
            if ops == '+':
                stack.append(stack[-1] + stack[-2])
            elif ops == 'D':
                stack.append(stack[-1] * 2)
            elif ops == 'C':
                stack.pop()
            else:
                stack.append(int(ops))
        
        for scores in stack:
            total += scores
        
        return total

