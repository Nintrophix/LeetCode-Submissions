# 242. Valid Anagram (Easy)
# https://leetcode.com/problems/valid-anagram/
# Submitted: 2026-12-11 15:13:38 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(1) (estimated)
# Runtime: 11 ms | Memory: 19.3 MB

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count = [0]*26
        ord_a = ord("a")
        for i in range(len(s)):
            count[ord(s[i])-ord_a] += 1
            count[ord(t[i])-ord_a] -= 1
        return all (c==0 for c in count)
