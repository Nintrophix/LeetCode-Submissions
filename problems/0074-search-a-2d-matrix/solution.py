# 74. Search a 2D Matrix (Medium)
# https://leetcode.com/problems/search-a-2d-matrix/
# Submitted: 2026-12-15 15:41:08 +05:30 | Accepted
# Time: O(log n) (estimated) | Space: O(1) (estimated)
# Runtime: 0 ms | Memory: 19.3 MB

class Solution:
    def searchMatrix(self, matrix, target):
        cols = len(matrix[0])
        lo = 0
        hi = len(matrix) * cols - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            val = matrix[mid // cols][mid % cols]
            if val == target:
                return True
            elif val < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return False
