class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        
        def dfs(x, y):
            if (not 0 <= x < m or
                not 0 <= y < n or
                grid[x][y] == '0'):
                return

            grid[x][y] = '0'

            dfs(x + 1, y)
            dfs(x - 1, y)
            dfs(x, y + 1)
            dfs(x, y - 1)

        count = 0
        for x in range(m):
            for y in range(n):
                if grid[x][y] == '1':
                    dfs(x, y)
                    count += 1

        return count