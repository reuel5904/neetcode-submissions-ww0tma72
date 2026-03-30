class Solution {
    /**
     * @param {string[]} tokens
     * @return {number}
     */
    evalRPN(tokens) {
        let stack = []

        for (let i = 0; i < tokens.length; i++) {
            let firstVal, secondVal
            switch (tokens[i]) {
                case '+':
                    firstVal = stack.pop();
                    secondVal = stack.pop()
                    stack.push(firstVal + secondVal)
                    break;
                case '-':
                    firstVal = stack.pop();
                    secondVal = stack.pop()
                    stack.push(secondVal - firstVal)
                    break;
                case '*':
                    stack.push(stack.pop() * stack.pop())
                    break;
                case '/':
                    firstVal = stack.pop();
                    secondVal = stack.pop()
                    stack.push(Math.trunc(secondVal / firstVal))
                    break;
                default:
                    stack.push(parseInt(tokens[i]))
                    break;
            }
            console.log(stack)
        }

        return stack[stack.length - 1]
    }
}
