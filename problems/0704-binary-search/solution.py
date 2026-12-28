# 704. Binary Search (Easy)
# https://leetcode.com/problems/binary-search/
# Submitted: 2026-12-17 11:35:18 +05:30 | Accepted
# Time: O(log n) (estimated) | Space: O(log n) (estimated)
# Runtime: 0 ms | Memory: 27.2 MB

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        def binary_search(left, right):
            if left > right:
                return -1
            mid = (left+right)//2
            if nums[mid] == target:
                return mid
            elif nums[mid]<target:
                return binary_search(mid+1, right)
            else:
                return binary_search(left, mid-1)
        return binary_search(0, len(nums)-1)
