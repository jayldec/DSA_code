class Graph:
    def __init__(self,edge,n):
        self.adjList=[[] for _ in range(n)]
        for (s,d) in edge:
            self.adjList[s].append(d)
            self.adjList[d].append(s)

def recursiveGraph(graph,s,seen):
    if len(s)==0:
        return
    v=s.pop()
    print(v)
    for u in graph.adjList[v]:
        if not seen[u]:
            seen[u]=True
            s.append(u)
    recursiveGraph(graph,s,seen)

if __name__ == '__main__':
    # List of graph edges as per the above diagram
    edges = [
        (1, 2), (1, 3), (1, 4), (2, 5), (2, 6), (5, 9),
        (5, 10), (4, 7), (4, 8), (7, 11), (7, 12)
        # vertex 0, 13, and 14 are single nodes
    ]

    # total number of nodes in the graph (labelled from 0 to 14)
    n = 13

    g=Graph(edges,n)
    seen = [False] * n
    s=[]

    for i in range(1,n):
        if not seen[i]:
            seen[i]=True
            s.append(i)
            recursiveGraph(g,s,seen)

