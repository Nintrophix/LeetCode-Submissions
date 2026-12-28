# 3964. Minimum Lights to Illuminate a Road (Medium)
# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
# Submitted: 2026-12-28 19:50:51 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 250 ms | Memory: 31 MB

class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n - 1, i + v) + 1] -= 1
        cover = dark = ans = 0
        for d in diff[:n]:
            cover += d
            if cover == 0:
                dark += 1
            else:
                ans += (dark + 2) // 3
                dark = 0
        return ans + (dark + 2) // 3
