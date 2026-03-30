class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        
        tCount = {}

        for char in t:
            tCount[char] = tCount.get(char, 0) + 1
        
        have = 0
        need = len(tCount)
        left = 0
        minLen = float('inf')
        window = {}
        result = [-1, -1]

        for right in range(len(s)):
            char = s[right]
            window[char] = window.get(char, 0) + 1

            if char in tCount and window[char] == tCount[char]:
                have += 1
            
            while have == need:
                if (right - left + 1) < minLen:
                    minLen = right - left + 1
                    result = [left, right]
                
                leftChar = s[left]
                window[leftChar] -= 1
                if leftChar in tCount and window[leftChar] < tCount[leftChar]:
                    have -= 1
                left += 1
            
        left, right = result
        return s[left:right + 1] if minLen < float('inf') else ""
