class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right

class BSTTraversal:
    def inorder(self,root):
        return self.inorder(root.left)+[root.val]+self.inorder(root.right) if root else []
    def preorder(self,root):
        return [root.val]+self.preorder(root.left)+self.preorder(root.right) if root else []
    def postorder(self,root):
        return self.postorder(root.left)+self.postorder(root.right)+[root.val] if root else []





# Sample BST
root = TreeNode(5)
root.left = TreeNode(3)
root.right = TreeNode(7)
root.left.left = TreeNode(2)
root.left.right = TreeNode(4)
root.right.left = TreeNode(6)
root.right.right = TreeNode(8)

traversal = BSTTraversal()
print("Recursive Inorder:", traversal.inorder(root))
print("Recursive Preorder:", traversal.preorder(root))
print("Recursive Postorder:", traversal.postorder(root))

# iterative_traversal = BSTTraversalIterative()
# print("Iterative Inorder:", iterative_traversal.inorder(root))
# print("Iterative Preorder:", iterative_traversal.preorder(root))
# print("Iterative Postorder:", iterative_traversal.postorder(root))

class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
class BST:
    def inorder(self,root):
        return self.inorder(root.left)+root.val+self.inorder(root.right) if root else []
    def preorder(self,root):
        return root.val+self.preorder(root.left)+self.preorder(root.right) if root else []
    def postorder(self,root):
        return self.postorder(root.left)+self.postorder(root.right)+root.val if root else []



