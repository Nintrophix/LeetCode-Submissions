# 1749. Maximum Absolute Sum of Any Subarray (Medium)
# https://leetcode.com/problems/maximum-absolute-sum-of-any-subarray/
# Submitted: 2026-12-15 09:16:53 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(1) (estimated)
# Runtime: 36 ms | Memory: 30.3 MB

class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        cur_max = 0
        cur_min = 0
        best = 0
        for x in nums:
            cur_max = max(cur_max + x, 0)
            cur_min = min(cur_min + x, 0)
            best = max(best, -cur_min, cur_max)
        return best
