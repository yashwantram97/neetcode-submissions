# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        node = root

        def invertBT(node):
            if node is None:
                return
            tmpLeft = node.left
            node.left = node.right
            node.right = tmpLeft
            invertBT(node.left)
            invertBT(node.right)
        
        invertBT(node)
        return node