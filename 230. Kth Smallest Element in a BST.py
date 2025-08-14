# Given the root of a binary search tree, and an integer k, return the kth smallest value (1-indexed) of all the values of the nodes in the tree.
# Input: root = [3,1,4,null,2], k = 1
# Output: 1
# Input: root = [5, 3, 6, 2, 4, null, null, 1], k = 3
# Output: 3
#
# Constraints:
#
# The
# number
# of
# nodes in the
# tree is n.
# 1 <= k <= n <= 104
# 0 <= Node.val <= 104

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: TreeNode, k: int) -> int:
        self.k = k
        self.result = None
        self.inorder(root)
        return self.result

    def inorder(self, root):
        if not root or self.result is not None:
            return
        self.inorder(root.left)
        self.k -= 1
        if self.k == 0:
            self.result = root.val
            return
        self.inorder(root.right)


