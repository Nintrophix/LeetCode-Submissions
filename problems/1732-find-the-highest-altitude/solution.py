# 1732. Find the Highest Altitude (Easy)
# https://leetcode.com/problems/find-the-highest-altitude/
# Submitted: 2026-12-12 18:49:30 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 0 ms | Memory: 19.1 MB

class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        return max(list(itertools.accumulate(gain, initial = 0)))
