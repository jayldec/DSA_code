# A path in a binary tree is a sequence of nodes where each pair of adjacent nodes in the sequence has an edge connecting them. A node can only appear in the sequence at most once. Note that the path does not need to pass through the root.
#
# The path sum of a path is the sum of the node's values in the path.
#
# Given the root of a binary tree, return the maximum path sum of any non-empty path.
#
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.max_sum = float('-inf')  # Initialize global max sum

        def dfs(node):
            if not node:
                return 0  # Base case

            # Recursively find max path sum for left & right, ignore negatives
            left_max = max(dfs(node.left), 0)
            right_max = max(dfs(node.right), 0)

            # Calculate max path sum including both left and right
            curr_sum = node.val + left_max + right_max

            # Update global max sum
            self.max_sum = max(self.max_sum, curr_sum)

            # Return max gain if extending to parent node
            return node.val + max(left_max, right_max)

        dfs(root)
        return self.max_sum  # Final result

