# 155. Min Stack (Medium)
# https://leetcode.com/problems/min-stack/
# Submitted: 2026-12-16 11:16:59 +05:30 | Accepted
# Time: O(n · 2ⁿ) (estimated) | Space: O(n) (estimated)
# Runtime: 264 ms | Memory: 31.1 MB

class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        cur = min(value, self.minStack[-1] if self.minStack else value)
        self.minStack.append(cur)

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()
        
    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()
