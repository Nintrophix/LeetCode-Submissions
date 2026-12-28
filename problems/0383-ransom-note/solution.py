# 383. Ransom Note (Easy)
# https://leetcode.com/problems/ransom-note/
# Submitted: 2026-12-11 15:23:55 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 0 ms | Memory: 19.4 MB

class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        for i in set(ransomNote):
            if magazine.count(i) < ransomNote.count(i):
                return False
        return True
