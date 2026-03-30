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

            print(stack)
        
        
        return int(stack[0])
        

        """
        [1, 2, +, 3, *, 4, -]

        stack = [1]
        stack = [1, 2]




        """