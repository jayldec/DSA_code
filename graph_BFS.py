# from collections import deque
#
#
# class Graph:
#     def __init__(self,edge,n):
#         self.adjlist=[[] for _ in range(n)]
#         for (s,d) in edge:
#             self.adjlist[s].append(d)
#             self.adjlist[d].append(s)
#
# def recursiveGraph(graph,q,seen):
#     if not q:
#         return
#     v=q.popleft()
#     print(v,end=" ")
#     for u in graph.adjlist[v]:
#         if not seen[u]:
#             seen[u]=True
#             q.append(u)
#
#     recursiveGraph(graph,q,seen)
#
#
#
# if __name__ == '__main__':
#     # List of graph edges as per the above diagram
#     edges = [
#         (1, 2), (1, 3), (1, 4), (2, 5), (2, 6), (5, 9),
#         (5, 10), (4, 7), (4, 8), (7, 11), (7, 12)
#         # vertex 0, 13, and 14 are single nodes
#     ]
#
#     # total number of nodes in the graph (labelled from 0 to 14)
#     n = 13
#
#     g=Graph(edges,n)
#     seen=[False] * n
#
#     q=deque()
#     for i in range(1,n):
#         if not seen[i]:
#             # mark the source vertex as discovered
#             seen[i] = True
#
#             # enqueue source vertex
#             q.append(i)
#
#             # start BFS traversal from vertex i
#             recursiveGraph(g,q,seen)
from typing import List, Any

#
# class Graph:
#     def __init__(self,edge,n):
#         self.neighbour=[[] for _ in range(n)]
#         for (s,d) in edge:
#             # self.neighbour[d].append(s)
#             self.neighbour[s].append(d)
#
#
#
#
# def DFSNew(graph,source):
#     g=graph
#     stack= [source]
#
#     while stack:
#         v=stack.pop(-1)
#         print(v)
#         for ne in  g.neighbour[v]:
#             stack.append(ne)
#
# def BFSNew(graph,source):
#     g=graph
#     queue=[]
#     queue.append(source)
#
#     while queue:
#         v=queue.pop(0)
#         print(v)
#         for ne in  g.neighbour[v]:
#             queue.append(ne)
#
# if __name__=="__main__":
#     edges = [
#         (1, 2), (1, 3), (1, 4), (2, 5), (2, 6), (5, 9),
#         (5, 10), (4, 7), (4, 8), (7, 11), (7, 12)
#         # vertex 0, 13, and 14 are single nodes
#     ]
#
#     # total number of nodes in the graph (labelled from 0 to 14)
#     n = 13
#
#     g = Graph(edges, n)
#
#     DFSNew(g,1)
#     BFSNew(g,1)
class Graph:
    def __init__(self,edge,n):
        self.neighbour=[[] for _ in range(n)]
        for (s,d) in edge:
            self.neighbour[s].append(d)
            self.neighbour[d].append(s)

def DFS(graph,source):
    g=graph
    stack=[source]
    visited=set()
    while stack:
        v=stack.pop(-1)
        print(v)
        visited.add(v)
        for ne in g.neighbour[v]:
            if ne not in visited:
                visited.add(ne)
                stack.append(ne)

def BFS(graph,source):
    g=graph
    queue=[source]
    visited=set()
    while queue:
        v=queue.pop(0)
        print(v)
        visited.add(v)
        for ne in g.neighbour[v]:
            if ne not in visited:
                visited.add(ne)
                queue.append(ne)




if __name__=="__main__":
    edges = [
        (1, 2), (1, 3), (1, 4), (2, 5), (2, 6), (5, 9),
        (5, 10), (4, 7), (4, 8), (7, 11), (7, 12)
        # vertex 0, 13, and 14 are single nodes
    ]

    # total number of nodes in the graph (labelled from 0 to 14)
    n = 13

    g = Graph(edges, n)
    print("DFS Traversal:")
    DFS(g,1)
    print("BFS Traversal:")
    BFS(g,1)









