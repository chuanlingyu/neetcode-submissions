class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda x: x[0])
        track = []

        for a, b in intervals:
            if not track or track[-1][1] < a:
                track.append([a, b])

            else:
                track[-1][1] = max(track[-1][1], b)

        return track