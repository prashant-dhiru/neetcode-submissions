# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import math

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        
        def isValidBSTLimit(node: Optional[TreeNode], limit:list) -> bool:
            if not node:
                return True

            if node.val <= limit[0] or node.val >= limit[1]:
                return False
            
            return isValidBSTLimit(node.left, [limit[0], node.val]) and isValidBSTLimit(node.right, [node.val, limit[1]])
        
        return isValidBSTLimit(root, [-math.inf, math.inf])