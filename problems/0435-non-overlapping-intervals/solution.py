# 435. Non-overlapping Intervals (Medium)
# https://leetcode.com/problems/non-overlapping-intervals/
# Submitted: 2026-12-15 15:23:57 +05:30 | Accepted
# Time: O(n log n) (estimated) | Space: O(n) (estimated)
# Runtime: 69 ms | Memory: 49.2 MB

class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key = lambda x: x[1])
        end = intervals[0][1]
        removed = 0
        for i in range(1, len(intervals)):
            if intervals[i][0] < end:
                removed += 1
            else:
                end = intervals[i][1]
        return removed
