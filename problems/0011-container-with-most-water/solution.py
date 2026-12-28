# 11. Container With Most Water (Medium)
# https://leetcode.com/problems/container-with-most-water/
# Submitted: 2026-12-28 20:21:34 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(1) (estimated)
# Runtime: 59 ms | Memory: 29.4 MB

class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        r = len(height)-1
        best = 0
        while l<r:
            best = max(best, min(height[l],height[r])*(r-l))
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return best
