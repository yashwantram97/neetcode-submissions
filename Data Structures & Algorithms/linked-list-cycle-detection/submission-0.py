# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        rabbit = head
        tortoize = head
        
        while rabbit and rabbit.next:
            rabbit = rabbit.next.next
            tortoize = tortoize.next
            if rabbit == tortoize:
                return True
        
        return False

        