class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        track = []
        n = len(temperatures)
        res = [0 for _ in range(n)]

        for i in range(n):
            if not track:
                track.append(i)
                continue

            while track and temperatures[track[-1]] < temperatures[i]:
                res[track[-1]] = i - track[-1]
                track.pop()

            track.append(i)

        return res