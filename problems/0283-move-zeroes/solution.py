# 283. Move Zeroes (Easy)
# https://leetcode.com/problems/move-zeroes/
# Submitted: 2026-12-11 09:58:08 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(1) (estimated)
# Runtime: 5 ms | Memory: 20.3 MB

class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        left = 0  # Index for the next non-zero element

        for right in range(len(nums)):
            if nums[right] != 0:
                if left != right:
                    nums[left], nums[right] = nums[right], nums[left]
                left += 1
