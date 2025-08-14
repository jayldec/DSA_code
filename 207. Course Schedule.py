# There are a total of numCourses courses you have to take, labeled from 0 to numCourses - 1. You are given an array prerequisites where prerequisites[i] = [ai, bi] indicates that you must take course bi first if you want to take course ai.
#
# For example, the pair [0, 1], indicates that to take course 0 you have to first take course 1.
# Return true if you can finish all courses. Otherwise, return false.
#
# Example 1:
#
# Input: numCourses = 2, prerequisites = [[1,0]]
# Output: true
# Explanation: There are a total of 2 courses to take.
# To take course 1 you should have finished course 0. So it is possible.
# Example 2:
#
# Input: numCourses = 2, prerequisites = [[1,0],[0,1]]
# Output: false
# Explanation: There are a total of 2 courses to take.
# To take course 1 you should have finished course 0, and to take course 0 you should also have finished course 1. So it is impossible.

class Solution:
    def dfs(self, preList, node, vis):
        if vis[node] == 1:
            return True

        if vis[node] == 2:
            return False

        vis[node] = 1

        for neighbor in preList[node]:
            if self.dfs(preList, neighbor, vis):
                return True

        vis[node] = 2

        return False

    def canFinish(self, numCourses, prerequisites):
        preList = [[] for _ in range(numCourses)]

        for course, prereq in prerequisites:
            preList[course].append(prereq)

        vis = [0] * numCourses

        for i in range(numCourses):
            if vis[i] == 0 and self.dfs(preList, i, vis):
                return False

        return True

    canFinish(2,[[1,0],[0,1]])

    def canFinish(numCourses: int, prerequisites: list[list[int]]) -> bool:
        graph = {i: [] for i in range(numCourses)}

        for course, pre in prerequisites:
            graph[pre].append(course)

        visited = [0] * numCourses  # 0 = unvisited, 1 = visiting, 2 = visited

        def hasCycle(course):
            if visited[course] == 1:  # Cycle detected
                return True
            if visited[course] == 2:  # Already checked node
                return False

            visited[course] = 1  # Mark as visiting
            for neighbor in graph[course]:
                if hasCycle(neighbor):
                    return True

            visited[course] = 2  # Mark as visited
            return False

        for course in range(numCourses):
            if hasCycle(course):
                return False

        return True
