# 1768. Merge Strings Alternately (Easy)
# https://leetcode.com/problems/merge-strings-alternately/
# Submitted: 2026-12-11 09:56:19 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(1) (estimated)
# Runtime: 47 ms | Memory: 19.2 MB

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
