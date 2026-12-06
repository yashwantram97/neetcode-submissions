# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        maxdepth = 0
        def preOrder(node, depth):
            nonlocal maxdepth
            if node is None:
                return
            depth += 1
            if depth > maxdepth:
                maxdepth = depth
            preOrder(node.left, depth)
            preOrder(node.right, depth)

        preOrder(root,0)
        return maxdepth
