class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        longest = 0
        maxFrequency = 0
        frequency = {}

        for right in range(len(s)):
            value = s[right]

            frequency[value] = frequency.get(value, 0) + 1
            maxFrequency = max(maxFrequency, frequency[value])
            windowSize = right - left + 1

            replacements = windowSize - maxFrequency
            
            if replacements > k:
                frequency[s[left]] -= 1
                left += 1

            longest = max(longest, right - left + 1)
        
        return longest