class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for word in strs:
            res += str(len(word)) + "#" + word
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            # Assign new variable
            j = i
            while s[j] != '#':
                j += 1
            
            # Get length of word, via prefixed number
            length = int(s[i:j])

            # Initiate i to start of word
            i = j + 1
            # Initiate j to the end of the word
            j = i + length

            # Get the word from i-j
            res.append(s[i:j])
            
            # Set i to the next word
            i = j
            
        return res
