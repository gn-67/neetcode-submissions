class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        #we can do a depth first search from each node
        #and we are building up our answer so we can use a backtracking approach 
        #we can track which index of the word we have fulfilled, and once we reach the end we can return true

        rows = len(board)
        cols = len(board[0])
        visited = set()


        def dfs(r, c, i):
            if i == len(word):
                return True
            
            if r < 0 or c < 0 or r >= rows or c >= cols or (r,c) in visited or board[r][c] != word[i]:
                return False
            
            visited.add((r,c))
            search = dfs(r+1, c, i+1) or dfs(r, c+1, i+1) or dfs(r-1, c, i+1) or dfs(r, c-1, i+1)
            visited.remove((r,c))
            
            return search
        
        for r in range(rows):
            for c in range(cols):
                if dfs(r,c,0):
                    return True
        return False
            
            
            
            