# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        serializedStr = ''

        def preOrder(node):
            nonlocal serializedStr

            if not node:
                serializedStr += ',N' if serializedStr else 'N'
                return
            
            serializedStr += f',{node.val}' if serializedStr else f'{node.val}'
            preOrder(node.left)
            preOrder(node.right)
        
        preOrder(root)
        return serializedStr # 1,2,N,N,3,4,N,N,5,N,N

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        
        preOrderList = collections.deque(data.split(','))

        def preOrder(lst):
            if not lst or lst[0] == 'N':
                lst.popleft()
                return None
            
            root = TreeNode(int(lst[0]))
            lst.popleft()
            root.left = preOrder(lst)
            root.right = preOrder(lst)

            return root
        
        return preOrder(preOrderList)
        
