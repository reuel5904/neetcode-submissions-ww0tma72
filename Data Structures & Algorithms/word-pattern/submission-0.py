class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        
        if len(pattern) != len(words):
            return False
        
        charToWord = {}
        wordToChar = {}

        for char, word in zip(pattern, words):
            if word in wordToChar and wordToChar[word] != char:
                return False
            if char in charToWord and charToWord[char] != word:
                return False
                
            wordToChar[word] = char
            charToWord[char] = word
        
        return True