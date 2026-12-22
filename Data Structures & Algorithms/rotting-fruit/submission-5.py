class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        #we need to run multi-source bfs
        #running bfs from poentially multiple different sources, and we keep track of each cycle as one increment of time
        #we need to map our where the rotten fruit are to start, and how many healthy fruit there are in the grid
        #when healthy fruit count reaches 0 we know we are done, and we start at the rotten fruit


        rows = len(grid)
        cols = len(grid[0])

        q = collections.deque()
        fresh = 0
        directions = [[0,1],[1,0],[-1,0],[0,-1]]
        visited = set()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    visited.add((r,c))
                    q.append((r,c))
                elif grid[r][c] == 1:
                    fresh += 1
        
        time = 0
        while q and fresh:
            time += 1
            for i in range(len(q)):
                #we process the nodes that were added at one increment in time
                row, col = q.popleft()

                for dr, dc in directions:
                    r = row + dr
                    c = col + dc

                    if r >= 0 and c >= 0 and r < rows and c < cols and (r,c) not in visited and grid[r][c] == 1:
                        visited.add((r,c))
                        fresh -= 1
                        q.append((r,c))
            
            
        if fresh > 0:
            return -1
        
        return time



