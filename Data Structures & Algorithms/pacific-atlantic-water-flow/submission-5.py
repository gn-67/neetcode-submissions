class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        #we can use dfs to explore the path on grid
        #we can sort of reverse the way we model a problem
        #if we run bfs on the outside nodes, while checking that a node near is smaller than it, so it could be flowed to
        #and we gather the nodes that can be reached by pacific and by atlantic
        #then we return the intersection


        rows = len(heights)
        cols = len(heights[0])
        pac = set()
        atl = set()


        def dfs(r, c, ocean, prevHeight):
            if r < 0 or c < 0 or r >= rows or c >= cols or (r,c) in ocean or prevHeight > heights[r][c]:
                return
            
            ocean.add((r,c))

            dfs(r + 1, c, ocean, heights[r][c])
            dfs(r, c+ 1, ocean, heights[r][c])
            dfs(r - 1, c, ocean, heights[r][c])
            dfs(r , c - 1, ocean, heights[r][c])

            return




        for r in range(rows):
            dfs(r,0,pac, heights[r][0])
            dfs(r,cols - 1, atl, heights[r][cols-1])

        
        for c in range(cols):
            dfs(0,c,pac, heights[0][c])
            dfs(rows - 1, c, atl, heights[rows-1][c])
        
        return list(pac.intersection(atl))














        