# Given the root of a binary tree, return the level order traversal of its nodes' values. (i.e., from left to right, level by level).
# Input: root = [3,9,20,null,null,15,7]
# Output: [[3],[9,20],[15,7]]
# Example 2:
#
# Input: root = [1]
# Output: [[1]]
# Example 3:
#
# Input: root = []
# Output: []


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        q = deque([root])  # Use deque for faster operations
        res = []

        while q:
            level_nodes = []
            for _ in range(len(q)):  # Process current level
                node = q.popleft()  # O(1) pop operation
                level_nodes.append(node.val)

                # Append children to the queue
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            res.append(level_nodes)  # Append current level

        return res

        # while q:
        #     level_size = len(q)  # Number of nodes at the current level
        #     level_nodes = []  # Stores values of the current level

        #     for _ in range(level_size):
        #         node = q.pop(0)  # Pop the first element in the queue
        #         level_nodes.append(node.val)  # Store the node's value

        #         # Add children to the queue
        #         if node.left:
        #             q.append(node.left)
        #         if node.right:
        #             q.append(node.right)

        #     res.append(level_nodes)  # Append the full level to the result

        # return res
