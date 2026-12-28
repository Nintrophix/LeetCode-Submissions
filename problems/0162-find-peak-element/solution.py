# 162. Find Peak Element (Medium)
# https://leetcode.com/problems/find-peak-element/
# Submitted: 2026-12-14 10:58:37 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(1) (estimated)
# Runtime: 0 ms | Memory: 19.3 MB

class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        return nums.index(max(nums))
