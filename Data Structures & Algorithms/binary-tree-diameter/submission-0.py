# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0
        def preOrder(node):
            nonlocal res
            if node is None:
                return 0 
            leftCount = preOrder(node.left)
            rightCount = preOrder(node.right)
            res = max(res, leftCount + rightCount)
            
            return 1 + max(leftCount,rightCount)
        
        preOrder(root)
        return res