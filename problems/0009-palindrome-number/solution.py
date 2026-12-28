# 9. Palindrome Number (Easy)
# https://leetcode.com/problems/palindrome-number/
# Submitted: 2026-12-11 22:00:38 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 14 ms | Memory: 19.3 MB

class Solution:
    def isPalindrome(self, x: int) -> bool:
        x = str(x)
        if x == x[::-1]:
            return True
        return False
