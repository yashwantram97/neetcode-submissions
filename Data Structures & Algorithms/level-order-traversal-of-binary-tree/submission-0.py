# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root: return []        
        
        q = collections.deque()
        res = [[]]
        current_level = 0
        q.append(root)

        while q:
            len_q = len(q)

            for _ in range(len_q):
                node = q.popleft()
                res[current_level].append(node.val)

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            if q:    
                current_level += 1
                res.append([])
        
        return res
        