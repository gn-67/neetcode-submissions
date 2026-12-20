"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        #we can use a hashmap to store the original node and its copy
        #and we propogate its copy by exploring the nodes neighbors and adding those copies to the nodes neighbors

        clones = {}
        def dfs(node):
            if node in clones:
                return clones[node]
            if not node:
                return


            copy = Node(val = node.val)
            clones[node] = copy

            for neighbor in node.neighbors:
                copy.neighbors.append(dfs(neighbor))

            return copy
            
        return dfs(node)