# 724. Find Pivot Index (Easy)
# https://leetcode.com/problems/find-pivot-index/
# Submitted: 2026-12-15 08:47:09 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 5250 ms | Memory: 20.2 MB

class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        for i in range(len(nums)):
            if sum(nums[:i]) == sum(nums[i+1:]):
                return i
        return -1
