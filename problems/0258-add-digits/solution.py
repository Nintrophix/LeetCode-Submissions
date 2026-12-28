# 258. Add Digits (Easy)
# https://leetcode.com/problems/add-digits/
# Submitted: 2026-12-11 09:58:14 +05:30 | Accepted
# Time: O(1) (estimated) | Space: O(1) (estimated)
# Runtime: 0 ms | Memory: 19.2 MB

class Solution:
    def addDigits(self, num: int) -> int:
        if num == 0:
            return 0
        elif num%9 == 0:
            return 9
        return num%9
