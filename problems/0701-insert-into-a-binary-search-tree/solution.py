# 701. Insert into a Binary Search Tree (Medium)
# https://leetcode.com/problems/insert-into-a-binary-search-tree/
# Submitted: 2026-12-18 14:05:07 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(h) (estimated)
# Runtime: 1 ms | Memory: 21 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        if root is None:
            return TreeNode(val)
        if val < root.val:
            root.left =  self.insertIntoBST(root.left, val)
        else:
            root.right =  self.insertIntoBST(root.right, val)
        return root
