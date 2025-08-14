from collections import deque
class Node:
    def __init__(self,value):
        self.value=value
        self.left=None
        self.right=None

def Bfs(root):
    queue=deque([root])
    while queue:
        v = queue.popleft()
        print(v.value)
        if v.left:
            queue.append(v.left)
        if v.right:
            queue.append((v.right))

        # print(root.value)
        # print(root.left.value)
        # print(root.right.value)
        # Bfs(root.left.left)
        # Bfs(root.left.right)
        # # if root.left.left:
        # #     print(root.left.left.value)
        # #     print(root.left.right.value)
        # # if root.right.right:
        # #     print(root.right.left.value)
        # #     print(root.right.right.value)
def BFS(root):
    queue=deque([root])
    while queue:
        v=queue.popleft()
        print(v.value)
        if v.left:
            queue.append(v.left)
        if v.right:
            queue.append(v.right)

def DFS(root):
    stack=[root]
    while stack:
        v=stack.pop()
        print(v.value)
        if v.right:
            stack.append(v.right)
        if v.left:
            stack.append(v.left)





if __name__=="__main__":
    root = Node(1)
    root.left = Node(4)
    root.right = Node(3)
    root.left.left = Node(2)
    root.left.right = Node(6)
    root.left.left.left = Node(22)
    root.left.right.right = Node(66)

    print("\nBFS of binary tree is")
    BFS(root)
    DFS(root)


