# 20. Valid Parentheses (Easy)
# https://leetcode.com/problems/valid-parentheses/
# Submitted: 2026-12-16 09:43:06 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 0 ms | Memory: 19.2 MB

class Solution:
    def isValid(self, s):
        pairs = {')': '(', ']': '[', '}': '{'}
        stack = []
        for ch in s:
            if ch in pairs:
                if not stack or stack[-1] != pairs[ch]:
                    return False
                stack.pop()
            else:
                stack.append(ch)
        return not stack
