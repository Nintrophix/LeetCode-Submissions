# 2119. A Number After a Double Reversal (Easy)
# https://leetcode.com/problems/a-number-after-a-double-reversal/
# Submitted: 2026-12-11 09:55:49 +05:30 | Accepted
# Time: O(1) (estimated) | Space: O(1) (estimated)
# Runtime: 0 ms | Memory: 19 MB

class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
        if num != 0 and num % 10 == 0:
            return False
        return True
