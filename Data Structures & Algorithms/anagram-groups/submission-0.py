class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        patterns = {}

        for word in strs:
            sortedLetters = ''.join(sorted(word))

            if sortedLetters in patterns:
                patterns[sortedLetters].append(word)
            else:
                patterns[sortedLetters] = [word]

        for words in patterns.values():
            result.append(words)
        
        return result