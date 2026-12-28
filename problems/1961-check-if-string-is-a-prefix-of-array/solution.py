# 1961. Check If String Is a Prefix of Array (Easy)
# https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/
# Submitted: 2026-12-19 12:01:15 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(1) (estimated)
# Runtime: 1 ms | Memory: 19.2 MB

class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        
        check = ''
        for i in words:
            check += i
            if len(check) == len(s) and check == s:
                return True
        return False
