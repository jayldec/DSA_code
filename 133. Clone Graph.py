# Input: adjList = [[]]
# Output: [[]]
#
# Input: adjList = [[2,4],[1,3],[2,4],[1,3]]
# Output: [[2,4],[1,3],[2,4],[1,3]]

# class Graph:
#     def __init__(self,edge):
#         # self.adj=[[]]
#         self.adj=edge
#
# def Clone(graph):
#     g=graph
#     stack=[]
#     for ne in graph.adj:
#         print(ne)
#         stack.append(ne)
#     print(stack)
#
# g=Graph([[2,4],[1,3],[2,4],[1,3]])
# Clone(g)
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

class Solution:
    def cloneGraph(self, node: 'Node') -> 'Node':
        if not node:
            return node
        neigh={}
        neigh[node]=Node(node.val)
        q=[node]
        while q:
            v=q.pop(0)
            for ne in v.neighbors:
                if ne not in neigh:
                    neigh[ne]=Node(ne.val)
                    q.append(ne)
                neigh[v].neighbors.append(neigh[ne])
        for key, value in neigh.items():
            print(f"Key: {key.val}, Value: {value.val}, Neighbors: {[n.val for n in value.neighbors]}")
        return neigh[node]




input=[[2,4],[1,3],[2,4],[1,3]]
output=[[2,4],[1,3],[2,4],[1,3]]
Solution.cloneGraph(input)

# 
# STD output :
# Key: 1, Value: 1, Neighbors: [2, 4]
# Key: 2, Value: 2, Neighbors: [1, 3]
# Key: 4, Value: 4, Neighbors: [1, 3]
# Key: 3, Value: 3, Neighbors: [2, 4]

def clonegraph(node):
    if not node:
        return node
    q=[node]
    neigh={}
    neigh[node]=Node(node.val)
    while q:
        v=q.pop(0)
        for ne in v.neighbors:
            if ne not in neigh:
                neigh[ne]=Node(ne.val)
                q.append(ne)
            neigh[v].neighbors.append(neigh[ne])

    return neigh[node]

