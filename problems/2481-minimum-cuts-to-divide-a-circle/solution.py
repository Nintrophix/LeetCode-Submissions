# 2481. Minimum Cuts to Divide a Circle (Easy)
# https://leetcode.com/problems/minimum-cuts-to-divide-a-circle/
# Submitted: 2026-12-11 09:55:19 +05:30 | Accepted
# Time: O(1) (estimated) | Space: O(1) (estimated)
# Runtime: 0 ms | Memory: 19.2 MB

class Solution:
    def numberOfCuts(self, n: int) -> int:
        if n == 1:
            return 0
        elif n%2 == 1:
            return n
        else:
            return int(n/2)
