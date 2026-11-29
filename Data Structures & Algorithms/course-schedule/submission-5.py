class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]

        for a, b in prerequisites:
            graph[b].append(a)

        track = [0] * numCourses

        def dfs(course):
            if track[course] == 1:
                return False

            elif track[course] == 2:
                return True

            track[course] = 1 

            for c in graph[course]:
                if not dfs(c):
                    return False

            track[course] = 2

            return True

        for n in range(numCourses):
            if not dfs(n):
                return False

        return True