#
#
#
# def MidLL(node):
#     slow=node
#     fast=node
#     while fast!=None and fast.next!=None:
#         slow=slow.next
#         fast=fast.next.next
#     return slow
#
# if __name__ == "__main__":
#     # Create a linked list
#     class Node:
#         def __init__(self,value):
#             self.value=value
#             self.next=None
#     class LinkedList:
#         def __init__(self):
#             self.head=None
#
#     ll = LinkedList()
#     ll.head = Node(1)
#     second = Node(2)
#     third = Node(3)
#
#     ll.head.next = second
#     second.next = third
#
#     # Find the middle node
#     mid_node = MidLL(ll.head)
#     print("Middle node value:", mid_node.value)

"""
DFS for a matrix, visiting all connected cells.
"""
def dfs_matrix(matrix):
    m, n = len(matrix), len(matrix[0])
    visited = set()
    result = []

    def explore(i, j):
        if not (0 <= i < m and 0 <= j < n):
            return
        if ((i,j)) in visited:
            return
        visited.add((i,j))
        result.append(matrix[i][j])  # process the cell

        # Explore neighbors (up, down, left, right)
        for deltaI, deltaJ in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            explore(i + deltaI, j + deltaJ)

    def dfs_driver():
        for i in range(m):
            for j in range(n):
                if (i, j) not in visited:
                    explore(i, j)

    dfs_driver()
    return result

"""
BFS for a matrix, visiting all connected cells.
"""
from collections import deque

def bfs_matrix(matrix, startI, startJ):
    m, n = len(matrix), len(matrix[0])
    visited = set()
    result = []

    queue = deque([(startI, startJ)])
    while queue:
        i, j = queue.popleft()
        if not (0 <= i < m and 0 <= j < n):
            continue
        if ((i, j)) in visited:
            continue
        visited.add((i, j))
        result.append(matrix[i][j])  # process the cell

        # Enqueue neighbors (up, down, left, right)
        for deltaI, deltaJ in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            queue.append((i + deltaI, j + deltaJ))

    return result

grid = [
    [1, 1, 0, 0],
    [1, 0, 0, 1],
    [0, 0, 1, 1],
    [1, 0, 1, 1]
]

r=dfs_matrix(grid)
print(r)


def bfsmatrix(matrix,start,stop):
    m,n=len(matrix),len(matrix[0])
    visited=set()
    queue = deque([(start, stop)])
    result = []
    while queue:
        i,j=queue.popleft()
        if not (0<=i <m and 0<=j<n):
            continue
        if ((i,j)) in visited:
            continue
        visited.add((i,j))
        result.append(matrix[i][j])
        for deltaI, deltaJ in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            queue.append((i + deltaI, j + deltaJ))
