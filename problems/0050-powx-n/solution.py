# 50. Pow(x, n) (Medium)
# https://leetcode.com/problems/powx-n/
# Submitted: 2026-12-16 14:59:38 +05:30 | Accepted
# Time: O(1) (estimated) | Space: O(1) (estimated)
# Runtime: 0 ms | Memory: 19.5 MB

class Solution:
    def myPow(self, x: float, n: int) -> float:
        return float(f"{x**n:.5f}")
