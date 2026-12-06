# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        if not root: return 0

        ans = ans = float('-inf')

        def calMaxSumViaPath(node):
            nonlocal ans

            if not node:
                return 0
            
            maxLeft = calMaxSumViaPath(node.left)
            maxRight = calMaxSumViaPath(node.right)
            maxCurrent = max(node.val, node.val+maxLeft, node.val+maxRight)
            ans = max(maxCurrent, node.val+maxLeft+maxRight, ans)

            return maxCurrent
        
        calMaxSumViaPath(root)
        return ans