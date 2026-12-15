class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        res = [0] * n

        track = []
        track.append(0)

        for i in range(n):
            while track and temperatures[track[-1]] < temperatures[i]:
                res[track[-1]] = i - track[-1]
                track.pop()

            track.append(i)

        return res