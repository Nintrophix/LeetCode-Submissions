# 912. Sort an Array (Medium)
# https://leetcode.com/problems/sort-an-array/
# Submitted: 2026-12-15 12:20:20 +05:30 | Accepted
# Time: O(n log n) (estimated) | Space: O(n) (estimated)
# Runtime: 625 ms | Memory: 28.7 MB

class Solution:
    def sortArray(self, arr: list[int]) -> list[int]:
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left, right = self.sortArray(arr[:mid]), self.sortArray(arr[mid:])
        result, i, j = [], 0, 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i]); i += 1
            else:
                result.append(right[j]); j += 1
        return result + left[i:] + right[j:]
