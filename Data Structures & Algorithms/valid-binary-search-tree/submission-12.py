# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        #we can use a minimum and a maximum and update them as we traverse down each side

        def dfs(node, minimum, maximum):
            if not node:
                return True
            
            if node.val <= minimum or node.val >= maximum:
                return False
            
            return dfs(node.right, node.val, maximum) and dfs(node.left, minimum, node.val)
        
        return dfs(root, -9999999, 999999)

        