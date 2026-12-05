class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        fresh = 0
        minutes = 0
        track = deque()

        for r in range(m):
            for c in range(n):
                if grid[r][c] == 1:
                    fresh += 1

                elif grid[r][c] == 2:
                    track.append((r, c))

        dir = [(0, 1), (0, -1), (1, 0), (-1, 0)]

        while track and fresh > 0:
            size = len(track)

            for _ in range(size):
                r, c = track.popleft()

                for dr, dc in dir:
                    nr = dr + r
                    nc = dc + c

                    if (0 <= nr < m and
                        0 <= nc < n and
                        grid[nr][nc] == 1):
                        fresh -= 1
                        grid[nr][nc] = 2
                        track.append((nr, nc))

            minutes += 1

        return minutes if fresh == 0 else -1