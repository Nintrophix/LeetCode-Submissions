# 53. Maximum Subarray (Medium)
# https://leetcode.com/problems/maximum-subarray/
# Submitted: 2026-12-15 08:56:06 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 39 ms | Memory: 31.1 MB

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        cur_max = nums[0]
        best_max= nums[0]
        for x in nums[1:]:
            cur_max = max(cur_max + x, x)
            best_max = max(best_max, cur_max)
        return best_max
