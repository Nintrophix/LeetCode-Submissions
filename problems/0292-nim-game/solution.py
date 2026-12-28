# 292. Nim Game (Easy)
# https://leetcode.com/problems/nim-game/
# Submitted: 2026-12-11 09:58:01 +05:30 | Accepted
# Time: O(1) (estimated) | Space: O(1) (estimated)
# Runtime: 0 ms | Memory: 19.2 MB

class Solution:
    def canWinNim(self, n: int) -> bool:
        if n%4 == 0:
            return False    
        return True
