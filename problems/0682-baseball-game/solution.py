# 682. Baseball Game (Easy)
# https://leetcode.com/problems/baseball-game/
# Submitted: 2026-12-16 12:36:58 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(n) (estimated)
# Runtime: 0 ms | Memory: 19.4 MB

class Solution:
    def calPoints(self, operations: list[str]) -> int:
        stack = []
        for i in operations:
            if i == '+':
                stack.append(stack[-1]+stack[-2])
            elif i == 'D':
                stack.append(stack[-1]*2)
            elif i == 'C':
                stack.pop()
            else: 
                stack.append(int(i))

        return sum(stack)
