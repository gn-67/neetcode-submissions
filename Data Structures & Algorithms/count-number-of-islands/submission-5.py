class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        #fastest way to traverse a grid is with BFS
        #we can iterate across the grid until we find an island, then we can explore the island and added each coordinate to a visited set
        #that way when we continue iterating, we can skip over nodes that have been visited already


        rows = len(grid)
        cols = len(grid[0])
        visited = set()
        count = 0


        def bfs(r,c):
            q = collections.deque()
            q.append((r,c))
            directions = [[0,1], [1,0], [-1, 0], [0,-1]]

            while q:
                row, col = q.popleft()

                for dr, dc in directions:
                    r = row + dr
                    c = col + dc

                    if r >= 0 and c >= 0 and r < rows and c < cols and grid[r][c] == "1" and (r,c) not in visited:
                        visited.add((r,c))
                        q.append((r,c))








        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visited:
                    visited.add((r,c))
                    count += 1
                    bfs(r,c)
        
        return count



        
        