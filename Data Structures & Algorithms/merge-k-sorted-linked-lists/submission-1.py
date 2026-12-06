# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        
        if len(lists) == 0:
            return None

        if sum(int(bool(x)) for x in lists) == 0:
            return None
        
        head = lists[0]

        for i, listt in enumerate(lists[1:]):
            li, lj, prev = head, listt, None
            
            while lj:
                nextLj = lj.next
                
                while li and lj.val >= li.val:
                    prev = li
                    li = li.next

                if li and prev:
                    prev.next = lj
                    lj.next = li
                    prev = lj
                elif li and prev is None:
                    lj.next = head
                    head = lj
                    prev = head
                else:
                    prev.next = lj
                    lj.next = None
                    prev = lj
                    
                lj = nextLj
        
        return head