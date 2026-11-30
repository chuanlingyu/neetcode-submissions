class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        track = []
        for a, b in points:
            dist = a ** 2 + b ** 2
            track.append([dist, a, b])

        heapq.heapify(track)

        res = []

        for _ in range(k):
            val = heapq.heappop(track)
            res.append([val[1], val[2]])

        return res