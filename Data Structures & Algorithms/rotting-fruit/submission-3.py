class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        m, n  = len(grid), len(grid[0])
        rotten = deque()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    fresh += 1
                elif grid[i][j] == 2:
                    rotten.append((i, j))

        dir = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        times = 0
        while rotten and fresh > 0:
            size = len(rotten)

            for _ in range(size):
                a, b = rotten.popleft()
                for dr, dc in dir:
                    nr = a + dr
                    nc = b + dc

                    if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        rotten.append((nr, nc))

                        fresh -= 1

            times += 1

        return times if fresh == 0 else -1