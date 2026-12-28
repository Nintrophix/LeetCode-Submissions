# 94. Binary Tree Inorder Traversal (Easy)
# https://leetcode.com/problems/binary-tree-inorder-traversal/
# Submitted: 2026-12-18 11:54:31 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(h) (estimated)
# Runtime: 0 ms | Memory: 19.2 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        result = []
        def inOrder(node):
            if node is None:
                return
            inOrder(node.left)
            result.append(node.val)
            inOrder(node.right)
        inOrder(root)
        return result
