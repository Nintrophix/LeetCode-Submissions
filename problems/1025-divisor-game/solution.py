# 1025. Divisor Game (Easy)
# https://leetcode.com/problems/divisor-game/
# Submitted: 2026-12-11 09:57:24 +05:30 | Accepted
# Time: O(1) (estimated) | Space: O(1) (estimated)
# Runtime: 0 ms | Memory: 19.2 MB

class Solution:
    def divisorGame(self, n: int) -> bool:
        if n%2 == 1:
            return False
        return True
