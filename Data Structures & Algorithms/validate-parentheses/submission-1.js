class Solution {
    /**
     * @param {string} s
     * @return {boolean}
     */
    isValid(s) {
        const stack = []
        let valid = {
            ')': '(',
            '}': '{',
            ']': '[',
        }

        for (let i = 0; i < s.length; i++) {
            if (s[i] === '(' || s[i] === '{' || s[i] === '[') {
                stack.push(s[i])
            } 

            else {
                if (stack[stack.length - 1] === valid[s[i]]) {
                    stack.pop();
                } else {
                    return false;
                }
            }
        }

        return stack.length === 0 
    }
}
