# 2651. Calculate Delayed Arrival Time (Easy)
# https://leetcode.com/problems/calculate-delayed-arrival-time/
# Submitted: 2026-12-11 11:50:43 +05:30 | Accepted
# Time: O(1) (estimated) | Space: O(1) (estimated)
# Runtime: 0 ms | Memory: 19.2 MB

class Solution:
    def findDelayedArrivalTime(self, arrivalTime: int, delayedTime: int) -> int:
        x = arrivalTime + delayedTime
        if x >= 24:
            return x -24
        return x
