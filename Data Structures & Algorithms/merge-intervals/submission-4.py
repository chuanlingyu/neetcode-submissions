class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        res = []

        for a, b in intervals:
            if not res or res[-1][1] < a:
                res.append([a, b])

            else:
                res[-1][1] = max(res[-1][1], b)

        return res