# 217. Contains Duplicate (Easy)
# https://leetcode.com/problems/contains-duplicate/
# Submitted: 2026-12-12 14:51:21 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 12 ms | Memory: 33.1 MB

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        return len(set(nums))<len(nums)
