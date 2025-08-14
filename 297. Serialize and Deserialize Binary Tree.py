# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None
from collections import deque


# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root):
        """Encodes a tree to a single string.

        :type root: TreeNode
        :rtype: str
        """

        def buildString(node):
            if not node:
                vals.append('#')
            else:
                vals.append(str(node.val))
                buildString(node.left)
                buildString(node.right)

        vals = []
        buildString(root)
        return ' '.join(vals)

    def deserialize(self, data):
        """Decodes your encoded data to tree.

        :type data: str
        :rtype: TreeNode
        """

        def buildTree():
            val = vals.popleft()
            if val == '#':
                return None
            else:
                node = TreeNode(int(val))
                node.left = buildTree()
                node.right = buildTree()
                return node

        vals = collections.deque(data.split())
        return buildTree()


# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))


from collections import deque


# class Codec:
#
#     def serialize(self, root):
#         """Encodes a tree to a single string.
#
#         :type root: TreeNode
#         :rtype: str
#         """
#         if not root:
#             return ''
#         q = deque([root])
#         res = ''
#         while q:
#             v = q.popleft()
#             res.join(str(v.val))
#             if v.left:
#                 q.append(v.left)
#             if v.right:
#                 q.append(v.right)
#         print(res)
#         return res
#
#     serialize(self,[1,2,3,None,None,4,5])