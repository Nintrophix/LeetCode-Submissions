# 852. Peak Index in a Mountain Array (Medium)
# https://leetcode.com/problems/peak-index-in-a-mountain-array/
# Submitted: 2026-12-14 11:01:56 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(1) (estimated)
# Runtime: 6 ms | Memory: 31.3 MB

class Solution:
    def peakIndexInMountainArray(self, arr: list[int]) -> int:
        return arr.index(max(arr))
