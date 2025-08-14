# Problem: Number of Connected Components in an Undirected Graph
# You are given an undirected graph with n nodes labeled from 0 to n-1 and a list of edges, where edges[i] = [u, v] represents a connection between node u and node v.
#
# Goal:
# Return the number of connected components in the graph.

from typing import List

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = list(range(n))  # Parent array for Union-Find
        rank = [1] * n  # Rank for path compression

        def find(x):
            """Find function with path compression."""
            if parent[x] != x:
                parent[x] = find(parent[x])  # Path compression
            return parent[x]

        def union(x, y):
            """Union function with rank optimization."""
            rootX = find(x)
            rootY = find(y)
            if rootX != rootY:  # Merge only if different components
                if rank[rootX] > rank[rootY]:
                    parent[rootY] = rootX
                elif rank[rootX] < rank[rootY]:
                    parent[rootX] = rootY
                else:
                    parent[rootY] = rootX
                    rank[rootX] += 1
                return True  # Successfully merged
            return False  # Already in the same component

        # Apply union on all edges
        components = n  # Start with `n` components
        for u, v in edges:
            if union(u, v):  # Merge nodes and decrement count if successful
                components -= 1

        return components
# Union-Find (Best)