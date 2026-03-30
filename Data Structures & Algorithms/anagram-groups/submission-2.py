class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        frequency = {}
        result = []

        for word in strs:
            sortedWord = "".join(sorted(word))
            
            if sortedWord in frequency:
                frequency[sortedWord].append(word)
            else:
                frequency[sortedWord] = [word]
        
        for words in frequency.values():
            result.append(words)
        
        return result