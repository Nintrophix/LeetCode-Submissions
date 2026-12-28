# 509. Fibonacci Number (Easy)
# https://leetcode.com/problems/fibonacci-number/
# Submitted: 2026-12-17 11:37:03 +05:30 | Accepted
# Time: O(2ⁿ) (estimated) | Space: O(n) (estimated)
# Runtime: 285 ms | Memory: 18.9 MB

class Solution:
    def fib(self, n: int) -> int:
        if n <= 1:
            return n
        return self.fib(n-1) + self.fib(n-2)
