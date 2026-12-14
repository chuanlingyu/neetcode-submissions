class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        track = []
        for a, b in points:
            track.append((a ** 2 + b ** 2, a, b))

        heapq.heapify(track)

        res = []
        for _ in range(k):
            dist, a, b = heapq.heappop(track)
            res.append((a, b))

        return res