# 700. Search in a Binary Search Tree (Easy)
# https://leetcode.com/problems/search-in-a-binary-search-tree/
# Submitted: 2026-12-18 14:36:14 +05:30 | Accepted
# Time: O(n) (estimated) | Space: O(1) (estimated)
# Runtime: 0 ms | Memory: 20.6 MB

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        while root and root.val != val:
            root = root.left if val < root.val else root.right
        return root
