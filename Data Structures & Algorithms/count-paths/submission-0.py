class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        paths_grid = [[0]*n for _ in range(m)]
        paths_grid[0][0] = 1

        for i in range(m):
            for j in range(n):
                if i - 1 >= 0:
                    paths_grid[i][j] += paths_grid[i-1][j]
                if j - 1 >= 0: 
                    paths_grid[i][j] += paths_grid[i][j-1]
        
        return paths_grid[-1][-1]


