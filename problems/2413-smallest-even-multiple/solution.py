# 2413. Smallest Even Multiple (Easy)
# https://leetcode.com/problems/smallest-even-multiple/
# Submitted: 2026-12-11 10:02:16 +05:30 | Accepted
# Time: O(1) (estimated) | Space: O(1) (estimated)
# Runtime: 0 ms | Memory: 19.1 MB

class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if n%2 == 0:
            return n
        return n*2
