# 2600. K Items With the Maximum Sum (Easy)
# https://leetcode.com/problems/k-items-with-the-maximum-sum/
# Submitted: 2026-12-11 10:27:42 +05:30 | Accepted
# Time: O(1) (estimated) | Space: O(1) (estimated)
# Runtime: 2 ms | Memory: 19.2 MB

class Solution:
    def kItemsWithMaximumSum(self, numOnes: int, numZeros: int, numNegOnes: int, k: int) -> int:
        return min(k, numOnes) - max(0, k-numOnes-numZeros)
