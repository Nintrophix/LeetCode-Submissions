# 1047. Remove All Adjacent Duplicates In String (Easy)
# https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/
# Submitted: 2026-12-16 10:57:33 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 19 ms | Memory: 20 MB

class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for x in s:
            if stack and stack[-1] == x:
                stack.pop()
            else:
                stack.append(x)
        return ''.join(stack)
