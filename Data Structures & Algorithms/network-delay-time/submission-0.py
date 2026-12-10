class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        edges = defaultdict(list)

        for u, v, t in times:
            edges[u].append((v, t)) # Format: (node, edge_weight)

        minHeap = [(0, k)] # Format: (cumulative_dist, node)
        visited = set()
        time = 0

        while minHeap:
            w1, n1 = heapq.heappop(minHeap) # w1: cumulative dist from the start, n1: the current node

            if n1 in visited:
                continue

            visited.add(n1)
            time = w1

            for n2, w2 in edges[n1]:
                if n2 not in visited:
                    heapq.heappush(minHeap, ((w1 + w2), n2))

        return time if len(visited) == n else -1 # Some items may be unreachable.