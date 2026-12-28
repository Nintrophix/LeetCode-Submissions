# 1. Two Sum (Easy)
# https://leetcode.com/problems/two-sum/
# Submitted: 2026-12-11 09:58:51 +05:30 | Accepted
# Time: O(n²) (estimated) | Space: O(1) (estimated)
# Runtime: 3516 ms | Memory: 19.5 MB

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            for j in range(len(nums)):
                if (i != j) and (nums[i]+nums[j] == target):
                    return [i,j]
