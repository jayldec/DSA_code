class BinaryTree:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def preOrder(root):
    if root:
        print(root.value)

        preOrder(root.left)

        preOrder(root.right)

def inOrder(root):
    if root:
        preOrder(root.left)

        print(root.value)

        preOrder(root.right)


def postOrder(root):
    if root:
        preOrder(root.left)

        preOrder(root.right)

        print(root.value)


if __name__ == "__main__":
    root = BinaryTree(1)
    root.left = BinaryTree(2)
    root.right = BinaryTree(3)
    root.left.left = BinaryTree(4)
    root.left.right = BinaryTree(5)

    print("\nPreorder traversal of binary tree is")
    preOrder(root)

    print("\nInorder traversal of binary tree is")
    inOrder(root)

    print("\nPostorder traversal of binary tree is")
    postOrder(root)