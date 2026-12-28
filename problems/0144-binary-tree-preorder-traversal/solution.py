# 144. Binary Tree Preorder Traversal (Easy)
# https://leetcode.com/problems/binary-tree-preorder-traversal/
# Submitted: 2026-12-18 11:55:34 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(h) (estimated)
# Runtime: 0 ms | Memory: 19.1 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        result = []
        def preOrder(node):
            if node is None:
                return
            result.append(node.val)
            preOrder(node.left)
            preOrder(node.right)
        preOrder(root)
        return result
