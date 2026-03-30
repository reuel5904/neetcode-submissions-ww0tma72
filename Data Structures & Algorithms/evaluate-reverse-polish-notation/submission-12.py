class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operands = ['+', '-', '*', '/']
        result = 0

        for num in tokens:
            if num in operands and len(stack) >= 2:
                val1 = int(stack.pop())
                val2 = int(stack.pop())

                if (num == '+'):
                    result = val2 + val1
                elif num == '-':
                    result = val2 - val1
                elif num == '*':
                    result = val2 * val1
                elif num == '/':
                    result = val2 / val1
                
                stack.append(result)
            else:
                stack.append(num)
        
        return int(stack[0])
        