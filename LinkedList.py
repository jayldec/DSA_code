class Node:
    def __init__(self,value=0,next=None):
        self.value=value
        self.next=next

class linkedList:
    def __init__(self):
        self.head=None
    def insertAtBegin(self,value):
        new_node=Node(value)
        if self.head==None:
            self.head=new_node
            return
        else:
            new_node.next=self.head
            self.head=new_node

    def insertAtIndex(self,value,index):
        if index==0:
            self.insertAtBegin(value)
            return
        pos=0
        current_node=self.head
        while (current_node != None and pos+1 != index):
            pos=pos+1
            current_node=current_node.next
        if current_node != None:
            new_node=Node(value)
            new_node.next=current_node.next
            current_node.next=new_node
        else:
            print("Index not present")

    def findLength(self):
        pos=0
        current_node=self.head
        while (current_node!=None):
            pos+=1
            current_node=current_node.next
        return pos

    def insertAtEnd(self,value):
        length=self.findLength()
        self.insertAtIndex(value,length)

    def insertAtEndScratch(self,value):
        new_node=Node(value)
        if self.head==None:
            self.head=new_node
            return
        current_node=self.head
        while current_node.next!=None:
            current_node=current_node.next
        current_node.next=new_node

    def updateNode(self,value,index):
        pos=0
        current_node=self.head
        if pos+1==index:
            current_node.value=value
        else:
            while (current_node!=None and pos+1 != index):
                pos+=1
                current_node=current_node.next
            if current_node !=None:
                current_node.value = value
            else:
                print("Index not present")

    def printLL(self):
        current_node=self.head
        while current_node!=None:
            print(current_node.value)
            current_node=current_node.next

    def removeNodeAtIndex(self,index):
        if index==1:
            self.head=self.head.next
            return
        pos=0
        current_node=self.head
        prev_node=self.head
        while (current_node!=None and pos+1!=index):
            pos+=1
            prev_node=current_node
            current_node=current_node.next
        if prev_node !=None and current_node !=None:
            prev_node.next=current_node.next
        else:
            print("Index is not present")

    def shuffleLL(self):
        lllength = llist.findLength()
        middle_point = int(lllength / 2)
        pos = 0
        current_node = self.head
        while current_node != None and pos + 1 != middle_point:
            pos += 1
            current_node = current_node.next
        pos_reverse = lllength
        while current_node != None and pos + 1 != lllength:
            print("printing values",current_node.next.value)
            pos += 1
            prev_node = current_node.next
            current_node=current_node.next
            self.insertAtIndex(value=prev_node.value, index=pos_reverse)
            self.removeNodeAtIndex(index=pos+1)
            print("position", pos_reverse)
            pos_reverse -= 2
    def searchInLinkedlist(self,value):
        if self.head.value==value:
            return True
        else:
            pos=0
            current_node=self.head
            while current_node!=None:
                if current_node.value==value:
                    return True
                pos+=1
                current_node=current_node.next
            if current_node==None:
                return False





# create a new linked list
llist = linkedList()

# # add nodes to the linked list
# llist.insertAtEnd('a')
# llist.insertAtEnd('b')
# llist.insertAtBegin('c')
# llist.insertAtEnd('d')
# llist.insertAtIndex('g', 2)
#
# # print the linked list
# print("Node Data:")
# llist.printLL()
#
# # remove nodes from the linked list
# print("\nRemove First Node:")
# llist.removeNodeAtIndex(1)
# llist.printLL()
# #
# print("\nRemove Last Node:")
# llist.removeNodeAtIndex(4)
# llist.printLL()
#
#
# print("\nUpdate node Value at Index 0:")
# llist.updateNode('z', 0)
# llist.printLL()
#
# print("\nSize of linked list:", llist.findLength())


# 1,2,3,4,5,6,none
#
# 1,6,2,5,3,4,none

val=1
for i in range(6):
    llist.insertAtIndex(val,i)
    val+=1

# # add nodes to the linked list
# llist.insertAtEnd('a')
# llist.insertAtEnd('b')
# llist.insertAtBegin('c')
# llist.insertAtEnd('d')
# llist.insertAtIndex('g', 2)

# print the linked list
print("Node Data:")
# llist.printLL()

# llist.shuffleLL()
res=llist.searchInLinkedlist(4)
print(res)
llist.printLL()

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

bfs_matrix(grid, 0, 0)
















