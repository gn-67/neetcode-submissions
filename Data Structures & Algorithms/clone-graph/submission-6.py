"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        cloneMap = {}

        #we want to run dfs on each node, returning the copy
        #and for each copy, we want to add its nieghbors as copies as well by exploring the nodes neighbors and adding them as copies to the current copies neighbors


        def dfs(node):
            if node in cloneMap:
                return cloneMap[node] #its been copied already
            
            if not node:
                return
            
            copy = Node(val = node.val)

            cloneMap[node] = copy

            for neighbors in node.neighbors:
                copy.neighbors.append(dfs(neighbors))
            
            return copy
        
        return dfs(node)
        