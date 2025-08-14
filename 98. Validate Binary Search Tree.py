# 98. Validate Binary Search Tree
# Given the root of a binary tree, determine if it is a valid binary search tree (BST).
#
# A valid BST is defined as follows:
#
# The left subtree of a node contains only nodes with keys less than the node's key.
# The right subtree of a node contains only nodes with keys greater than the node's key.
# Both the left and right subtrees must also be binary search trees.
# Input: root = [2,1,3]
# Output: true
# Input: root = [5,1,4,null,null,3,6]
# Output: false
# Explanation: The root node's value is 5 but its right child's value is 4.

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque


class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def inOrder(root):
            if not root:
                return []
            return inOrder(root.left) + [root.val] + inOrder(root.right)

        vals = inOrder(root)

        for i in range(1, len(vals)):
            if vals[i] <= vals[i - 1]:
                return False
        return True

##Best solution
prev = None  # To track the previous node value


def inorder(node):
    nonlocal prev
    if not node:
        return True
    if not inorder(node.left):  # Check left subtree
        return False
    if prev is not None and node.val <= prev:  # Check current node
        return False
    prev = node.val
    return inorder(node.right)  # Check right subtree


return inorder(root)

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def helper(node,low,high):
            if not node:
                return True
            if not (low<node.val<high):
                return False
            return helper(node.left,low,node.val) and helper(node.right,node.val,high)
        return helper(root,float('-inf'),float('inf'))

