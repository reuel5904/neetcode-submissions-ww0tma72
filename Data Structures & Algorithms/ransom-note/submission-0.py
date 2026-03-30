class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        frequency = {}

        for char in magazine:
            frequency[char] = frequency.get(char, 0) + 1
        
        for char in ransomNote:
            if frequency.get(char, 0) == 0:
                return False
            
            frequency[char] -= 1
        
        return True