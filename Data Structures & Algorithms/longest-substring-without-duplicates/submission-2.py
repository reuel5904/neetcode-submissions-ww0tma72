class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()
        L = 0
        maxLength = 0
        length = 0

        for R in range(len(s)):
            while s[R] in seen:
                seen.remove(s[L])
                L += 1
                length -= 1

            seen.add(s[R])
            length += 1
            maxLength = max(maxLength, length)
        
        return maxLength

