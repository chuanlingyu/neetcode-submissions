class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        for a, b in points:
            distance = math.pow(a, 2) + math.pow(b, 2)

            heap.append([distance, a, b])
        
        heapq.heapify(heap)

        res = []

        for _ in range(k):
            dist, a, b = heapq.heappop(heap)

            res.append([a, b])

        return res