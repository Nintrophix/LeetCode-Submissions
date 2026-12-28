# 128. Longest Consecutive Sequence (Medium)
# https://leetcode.com/problems/longest-consecutive-sequence/
# Submitted: 2026-12-14 13:12:11 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 45 ms | Memory: 36.6 MB

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s, best = set(nums), 0
        for x in s:
            if x-1 not in s:
                y = x +1
                while y in s:
                    y += 1
                best = max(best, y-x)
        return best
