# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = None
        kth = k

        def inOrder(node):
            nonlocal res
            nonlocal kth
            
            if not node or res is not None:
                return

            inOrder(node.left)
            if res is None and kth - 1 == 0:
                res = node.val
            kth -= 1
            inOrder(node.right)
        
        inOrder(root)
        return res