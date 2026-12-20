class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        #edges are undirected, which means it goes both ways
        #so we can make a map

        #a tree is valid if there are no cycles and no disconnected components
        #so theoretically, we should be able to visit every node in one walk
        #we can use a visited set
        #if we still have nodes unvisited, we return false becase it means some nodes are disconnected
        #cycle means we can't visit nodes we've  already visited

        adjMap = {i : [] for i in range(n)}
        for edge in edges:
            adjMap[edge[0]].append(edge[1])
            adjMap[edge[1]].append(edge[0])
        
        visited = set()

        def dfs(node, prev):
            if node in visited:
                return False
            
            visited.add(node)

            for neighbor in adjMap[node]:
                if neighbor == prev:
                    continue
                if not dfs(neighbor, node):
                    return False
                
            return True
        
        if not dfs(0,0):
            return False

        
        if len(visited) != n:
            return False
        
        return True


        