# 1480. Running Sum of 1d Array (Easy)
# https://leetcode.com/problems/running-sum-of-1d-array/
# Submitted: 2026-12-12 18:45:42 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 1 ms | Memory: 19.2 MB

class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        return list(itertools.accumulate(nums))
