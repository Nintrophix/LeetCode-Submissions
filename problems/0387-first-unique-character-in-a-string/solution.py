# 387. First Unique Character in a String (Easy)
# https://leetcode.com/problems/first-unique-character-in-a-string/
# Submitted: 2026-12-11 12:22:49 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 69 ms | Memory: 19.5 MB

class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq = {}
        for ch in s:
            freq[ch] = freq.get(ch,0)+1
        for i in range(len(s)):
            if freq[s[i]] == 1:
                return i
        return -1
