# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        res = True
        prev = float('-inf')
        
        def inOrder(node):
            nonlocal res
            nonlocal prev

            if not node or not res:
                return

            inOrder(node.left)
            
            if prev >= node.val:
                res = False
            prev = node.val
            
            inOrder(node.right)
        
        inOrder(root)
        return res