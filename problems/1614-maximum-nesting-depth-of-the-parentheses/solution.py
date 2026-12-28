# 1614. Maximum Nesting Depth of the Parentheses (Easy)
# https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses/
# Submitted: 2026-12-11 09:57:09 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(1) (estimated)
# Runtime: 1 ms | Memory: 19.2 MB

class Solution:
    def maxDepth(self, s: str) -> int:
        depth = 0
        max_depth = 0
        for i in s:
            if i == '(':
                depth += 1
                max_depth = max(max_depth, depth)
            elif i == ')':
                depth -= 1


        return max_depth
