class Solution:

    def encode(self, strs: List[str]) -> str:
        encodedString = ""
        for word in strs:
            encodedString += str(len(word)) + "#" + word
        return encodedString

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):
            # Assign j to i
            j = i

            # While s[j] isnt a '#', increment j
            while s[j] != '#':
                j += 1

            # Get length of string (prefix)
            length = int(s[i:j])

            # Initialize i to j + 1 (the first letter after the #)
            # Initialize j to i + length (the last letter)
            i = j + 1
            j = i + length

            # Append string to result
            result.append(s[i:j])

            # Reassign i's start to where j is
            i = j 

        return result
        