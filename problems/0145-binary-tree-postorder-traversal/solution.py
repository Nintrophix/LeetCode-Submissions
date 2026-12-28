# 145. Binary Tree Postorder Traversal (Easy)
# https://leetcode.com/problems/binary-tree-postorder-traversal/
# Submitted: 2026-12-18 11:56:14 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(h) (estimated)
# Runtime: 0 ms | Memory: 19.3 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        result = []
        def postOrder(node):
            if node is None:
                return
            postOrder(node.left)
            postOrder(node.right)
            result.append(node.val)
        postOrder(root)
        return result
