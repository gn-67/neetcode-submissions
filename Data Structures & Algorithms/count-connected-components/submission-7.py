class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        adjMap = {i : [] for i in range(n)}
        for edge in edges:
            adjMap[edge[0]].append(edge[1])
            adjMap[edge[1]].append(edge[0])
        
        visited = set()
        count = 0

        def dfs(node, prev):
            if node in visited:
                return
            
            visited.add(node)

            for neighbor in adjMap[node]:
                if neighbor == prev:
                    continue
                dfs(neighbor, node)
                
            return 
        
        for node in range(n):
            if node not in visited:
                count += 1
                dfs(node, node)
        return count

        