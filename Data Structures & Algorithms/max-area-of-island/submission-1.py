class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        areas = []
        current_area = 0
        rows = len(grid)
        cols = len(grid[0])
        visited = [[False]*cols for _ in range(rows)] 

        def is_island(i,j):
            if i < 0 or i >= rows:
                return False
            if j < 0 or j >= cols:
                return False

            if grid[i][j] == 0:
                return False

            return True 
        
        def has_visited(i, j):
            if visited[i][j] is False:
                visited[i][j] = True
                return False
            else: 
                return True

        def dfs(i, j, current_area):
            
            directions = [(i+1, j), (i-1, j), (i, j-1), (i, j+1)]
            for new in directions: 
                if is_island(new[0], new[1]) and not has_visited(new[0], new[1]):
                    current_area += 1
                    current_area = dfs(new[0], new[1], current_area)
                else:
                    continue 
            return current_area

        for i in range(rows):
            for j in range(cols):
                if is_island(i, j) and not has_visited(i, j):
                    current_area = dfs(i, j, 1)
                    areas.append(current_area)
                current_area = 0

        return max(areas) if areas else 0 