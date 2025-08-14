class BinaryTree:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

    def insertLeft(self, value):
        if self.left is None:
            self.left = BinaryTree(value)  # Create new node
        else:
            tree = BinaryTree(value)  # New node for insertion
            tree.left = self.left  # Move existing left subtree under new node
            self.left = tree  # Update parent reference

    def insertRight(self, value):
        if self.right is None:
            self.right = BinaryTree(value)  # Create new node
        else:
            tree = BinaryTree(value)
            tree.right = self.right
            self.right = tree







if __name__=="__main__":
    tree=BinaryTree('a')
    # print(tree.value)
    # print(tree.left)
    # print(tree.right)

    a_node = BinaryTree('a')
    a_node.insertLeft('b')
    a_node.insertRight('c')
    print(a_node.value)
    print(a_node.left)
    print(a_node.right)
    b_node=BinaryTree(a_node.left)
    b_node.insertRight('d')
    print(b_node.right)
    c_node = BinaryTree(a_node.right)
    c_node.insertLeft('e')
    c_node.insertRight('f')
    print(c_node.left)
    print(c_node.right)
    d_node = BinaryTree(b_node.right)
    e_node = c_node.left
    f_node = c_node.right

    print(a_node.value)  # a
    print(b_node.value)  # b
    print(c_node.value)  # c
    print(d_node.value)  # d
    # print(e_node.value)  # e
    # print(f_node.value)  # f

class BinaryTree:
    def __init__(self,value,left,right):
        self.value=value
        self.left=left
        self.right=right

    def insertLeft(self,value):
        if self.left is None:
            self.left=BinaryTree(value)
        else:
            tree=BinaryTree(value)
            tree.left=



