class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        final = ""
        if len(word1) > len(word2):
            length = len(word1)
        else:
            length = len(word2)
        for i in range(length):
            try:
                final += word1[i]
            except IndexError:
                pass
            try:
                final += word2[i]
            except IndexError:
                pass
        return final