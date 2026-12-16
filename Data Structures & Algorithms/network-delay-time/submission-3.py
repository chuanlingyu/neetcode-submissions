class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)
        
        for u, v, t in times:
            graph[u].append((v, t))

        visited = set()
        heap = [(0, k)]

        time = 0
        while heap:
            t1, n1 = heapq.heappop(heap)

            if n1 in visited:
                continue

            time = t1
            visited.add(n1)
            for n2, t2 in graph[n1]:
                if n2 not in visited:
                    heapq.heappush(heap, (t1 + t2, n2))

        return time if len(visited) == n else -1