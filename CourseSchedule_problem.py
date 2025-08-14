from collections import defaultdict, deque
from typing import List


class Graph:
    def __init__(self, edge,numCourses):
        self.adjlist = [[] for _ in range(numCourses)]
        for [s,d] in edge:
            self.adjlist[d].append(s)

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Build the graph
        graph = Graph(prerequisites,numCourses)

        # Result list to store the topological order
        res = []
        # Visited array: 0 = unvisited, 1 = visiting, 2 = visited
        visited = [0] * numCourses

        # DFS function to perform topological sort
        def dfs(node):
            if visited[node] == 1:
                return False  # Cycle detected
            if visited[node] == 2:
                return True  # Already processed

            visited[node] = 1  # Mark as visiting
            for neighbor in graph.adjlist[node]:
                if not dfs(neighbor):
                    return False  # Cycle detected in subtree
            visited[node] = 2  # Mark as visited
            res.append(node)  # Add to result
            return True

        # Perform DFS for all unvisited nodes
        for i in range(numCourses):
            if visited[i] == 0:
                if not dfs(i):
                    return []  # If cycle detected, return empty list

        # Reverse the result to get the correct order
        return res[::-1]
# Test case
prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
numCourses = 4
solution = Solution()
print(solution.findOrder(numCourses, prerequisites))  # Output: [0, 1, 2, 3] or [0, 2, 1, 3]



