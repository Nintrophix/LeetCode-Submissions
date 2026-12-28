# 56. Merge Intervals (Medium)
# https://leetcode.com/problems/merge-intervals/
# Submitted: 2026-12-15 15:31:56 +05:30 | Accepted
# Time: O(n log n) (estimated) | Space: O(n) (estimated)
# Runtime: 8 ms | Memory: 23.3 MB

class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        res = [intervals[0]]
        for s, e in intervals[1:]:
            if s <= res[-1][1]:
                res[-1][1] = max(res[-1][1], e)
            else:
                res.append([s, e])
        return res
