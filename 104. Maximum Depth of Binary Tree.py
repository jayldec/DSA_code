# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
#DFS
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        lengthleft = self.maxDepth(root.left)
        lengthright = self.maxDepth(root.right)
        return 1 + max(lengthleft, lengthright)

#BFS
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # if not root:
        #     return 0
        # lengthleft=self.maxDepth(root.left)
        # lengthright=self.maxDepth(root.right)
        # return 1+max(lengthleft,lengthright)

        if not root:
            return 0
        q = [root]
        count = 0
        while q:
            count += 1
            for _ in range(len(q)):
                v = q.pop(0)
                if v.left:
                    q.append(v.left)
                if v.right:
                    q.append(v.right)
        return count