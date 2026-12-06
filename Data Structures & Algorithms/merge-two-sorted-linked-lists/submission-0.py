# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        if list1 is None and list2 is None:
            return list1
        elif list1 is None:
            return list2
        elif list2 is None:
            return list1
        
        headOne = list1
        headTwo = list2
        
        if headOne.val > headTwo.val:
            newHead = headTwo
            headTwo = headTwo.next
        else:
            newHead = headOne
            headOne = headOne.next

        startHead = newHead

        while headOne is not None and headTwo is not None:
            if headOne.val < headTwo.val:
                startHead.next = headOne
                headOne = headOne.next
            else:
                startHead.next = headTwo
                headTwo = headTwo.next
            startHead = startHead.next
        
        if headOne is None:
            startHead.next = headTwo
        else:
            startHead.next = headOne

        return newHead
            