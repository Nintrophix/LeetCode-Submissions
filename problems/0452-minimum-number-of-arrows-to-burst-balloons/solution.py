# 452. Minimum Number of Arrows to Burst Balloons (Medium)
# https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/
# Submitted: 2026-12-15 15:27:31 +05:30 | Accepted
# Time: O(n log n) (estimated) | Space: O(n) (estimated)
# Runtime: 63 ms | Memory: 53.5 MB

class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key = lambda x: x[1])
        end = points[0][1]
        arrows = 1
        for s, e in points:
            if s > end:
                arrows += 1
                end = e
        return arrows
