class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        required = defaultdict(list)
        for a, b in prerequisites:
            required[b].append(a)

        state = [0 for _ in range(numCourses)]

        def dfs(course):
            if state[course] == 1:
                return False

            if state[course] == 2:
                return True

            state[course] = 1

            for num in required[course]:
                if not dfs(num):
                    return False

            state[course] = 2

            return True

        for i in range(numCourses):
            if not dfs(i):
                return False

        return True