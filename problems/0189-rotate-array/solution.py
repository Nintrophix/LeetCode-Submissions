# 189. Rotate Array (Medium)
# https://leetcode.com/problems/rotate-array/
# Submitted: 2026-12-14 09:22:05 +05:30 | Accepted
# Time: O(1) (estimated) | Space: O(n) (estimated)
# Runtime: 27 ms | Memory: 35.2 MB

class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k=k%len(nums)
        nums[:] = nums[-k:] + nums[:-k]
