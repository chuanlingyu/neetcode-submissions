class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        track = []
        res = [0 for _ in range(len(temperatures))]

        for i in range(len(temperatures)):
            if not track:
                track.append(i)
                continue

            while track and temperatures[track[-1]] < temperatures[i]:
                res[track[-1]] = i - track[-1]
                track.pop()

            track.append(i)

        return res