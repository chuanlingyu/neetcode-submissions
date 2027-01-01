class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        graph = defaultdict(list)

        for u, v, t in times:
            graph[u].append((v, t))
        
        track = [(0, k)]

        visited = set()

        smallest = 0
        while track:
            t, v = heapq.heappop(track)

            if v in visited:
                continue

            visited.add(v)
            smallest = t

            for v1, t1 in graph[v]:
                heapq.heappush(track, ((t + t1), v1))

        return smallest if len(visited) == n else -1