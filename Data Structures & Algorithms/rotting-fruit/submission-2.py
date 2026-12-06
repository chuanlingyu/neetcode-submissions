class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        track = deque()
        minutes = 0
        m, n = len(grid), len(grid[0])

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    fresh += 1

                elif grid[r][c] == 2:
                    track.append((r, c))

        while track and fresh > 0:
            size = len(track)
            dir = [(1, 0), (-1, 0), (0, 1), (0, -1)]

            for _ in range(size):
                r, c = track.popleft()
                
                for dr, dc in dir:
                    nr = r + dr
                    nc = c + dc

                    if (0 <= nr < m and 
                        0 <= nc < n and
                        grid[nr][nc] == 1):
                        fresh -= 1
                        grid[nr][nc] = 2
                        track.append((nr, nc))

            minutes += 1

        return minutes if fresh == 0 else -1