class Solution:
    def isPalindrome(self, s: str) -> bool:
        valid = ''.join(c.lower() for c in s if c.isalnum())
        L = 0
        R = len(valid) - 1

        while L < R:
            print(valid[L], valid[R])
            if valid[L] != valid[R]:
                return False
            L += 1
            R -= 1
        
        return True